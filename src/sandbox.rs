//! Container universes. Every check runs twice: against SRC and against a sham (an empty SRC).
//! A check prints one JSON line, {"verdict": "pass" | "fail", "witness": ...}; anything else is an error.

use crate::trace::sha256_hex;
use anyhow::{Context, Result, bail};
use serde_json::{Value, json};
use std::path::{Path, PathBuf};
use std::process::{Command, Stdio};
use std::time::{Duration, Instant};

pub const DOCKERFILE: &str = include_str!("../container/Dockerfile");

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
pub enum Verdict {
    Pass,
    Fail,
    Error,
}

impl Verdict {
    pub fn as_str(self) -> &'static str {
        match self {
            Verdict::Pass => "pass",
            Verdict::Fail => "fail",
            Verdict::Error => "error",
        }
    }
}

#[derive(Clone, Debug)]
pub struct Run {
    pub verdict: Verdict,
    pub witness: Value,
    pub stderr: String,
    pub seconds: f64,
}

impl Run {
    pub fn json(&self) -> Value {
        json!({"verdict": self.verdict.as_str(), "witness": self.witness, "stderr": self.stderr, "seconds": self.seconds})
    }
}

pub fn parse_output(stdout: &str) -> (Verdict, Value) {
    for line in stdout.lines().rev() {
        let l = line.trim();
        if l.starts_with('{') {
            if let Ok(v) = serde_json::from_str::<Value>(l) {
                let w = v.get("witness").cloned().unwrap_or(Value::Null);
                return match v.get("verdict").and_then(Value::as_str) {
                    Some("pass") => (Verdict::Pass, w),
                    Some("fail") => (Verdict::Fail, w),
                    _ => (Verdict::Error, json!("no pass/fail verdict")),
                };
            }
        }
    }
    (Verdict::Error, json!("no JSON verdict line"))
}

fn tail(s: &str, n: usize) -> String {
    let c: Vec<char> = s.chars().collect();
    c[c.len().saturating_sub(n)..].iter().collect()
}

/// The last 600 characters of stderr, as stored in the trace.
const STDERR: usize = 600;

/// Kills the process group led by `pid`, so programs a check launched cannot hold its pipes open.
fn kill_group(pid: u32) {
    Command::new("kill")
        .args(["-KILL", "--", &format!("-{pid}")])
        .stderr(Stdio::null())
        .status()
        .ok();
}

/// True once `pid` has exited, without reaping it (`WNOWAIT`).
fn exited_unreaped(pid: u32) -> bool {
    let mut info: libc::siginfo_t = unsafe { std::mem::zeroed() };
    let r = unsafe {
        libc::waitid(
            libc::P_PID,
            pid as libc::id_t,
            &mut info,
            libc::WEXITED | libc::WNOHANG | libc::WNOWAIT,
        )
    };
    r != 0 || unsafe { info.si_pid() } != 0
}

fn run_cmd(mut cmd: Command, timeout: Duration, cleanup: &dyn Fn()) -> Run {
    let t0 = Instant::now();
    std::os::unix::process::CommandExt::process_group(&mut cmd, 0);
    cmd.stdout(Stdio::piped())
        .stderr(Stdio::piped())
        .stdin(Stdio::null());
    let mut child = match cmd.spawn() {
        Ok(c) => c,
        Err(e) => {
            return Run {
                verdict: Verdict::Error,
                witness: json!(format!("spawn: {e}")),
                stderr: String::new(),
                seconds: 0.0,
            };
        }
    };
    let (out_r, err_r) = (child.stdout.take().unwrap(), child.stderr.take().unwrap());
    let ho = std::thread::spawn(move || {
        let mut v = Vec::new();
        std::io::Read::read_to_end(
            &mut std::io::BufReader::new(out_r).take_limit(4 << 20),
            &mut v,
        )
        .ok();
        v
    });
    let he = std::thread::spawn(move || {
        let mut v = Vec::new();
        std::io::Read::read_to_end(
            &mut std::io::BufReader::new(err_r).take_limit(4 << 20),
            &mut v,
        )
        .ok();
        v
    });
    let mut timed_out = false;
    let pid = child.id();
    loop {
        if exited_unreaped(pid) {
            // The leader is a zombie until reaped, so its process group id cannot be reused yet:
            // killing the group here only reaches programs the check left behind.
            kill_group(pid);
            break;
        }
        if t0.elapsed() > timeout {
            kill_group(pid);
            cleanup();
            timed_out = true;
            break;
        }
        std::thread::sleep(Duration::from_millis(20));
    }
    child.wait().ok();
    let (out, err) = (ho.join().unwrap_or_default(), he.join().unwrap_or_default());
    let seconds = (t0.elapsed().as_secs_f64() * 1000.0).round() / 1000.0;
    if timed_out {
        return Run {
            verdict: Verdict::Error,
            witness: json!("timeout"),
            stderr: String::from_utf8_lossy(&err).into_owned(),
            seconds,
        };
    }
    let (verdict, witness) = parse_output(&String::from_utf8_lossy(&out));
    Run {
        verdict,
        witness,
        stderr: String::from_utf8_lossy(&err).into_owned(),
        seconds,
    }
}

trait TakeLimit: Sized {
    fn take_limit(self, n: u64) -> std::io::Take<Self>;
}
impl<R: std::io::Read> TakeLimit for R {
    fn take_limit(self, n: u64) -> std::io::Take<Self> {
        std::io::Read::take(self, n)
    }
}

/// What a check may touch: the capabilities the membrane let through (`src`: SRC read-only at
/// /src, `tmp`: a writable /tmp, `seed`: JANEWAY_SEED, `tool:<name>`: that tool's Unix socket at
/// /run/janeway/<name>.sock), and its fresh seed.
#[derive(Clone, Debug, Default)]
pub struct Grant {
    pub caps: Vec<String>,
    pub seed: Option<String>,
    pub tools: std::collections::BTreeMap<String, PathBuf>,
}

impl Grant {
    /// Protocols 1-2: SRC and /tmp, no seed, no tools.
    pub fn legacy() -> Self {
        Grant {
            caps: vec!["src".into(), "tmp".into()],
            ..Default::default()
        }
    }
    pub fn has(&self, c: &str) -> bool {
        self.caps.iter().any(|x| x == c)
    }
}

pub trait Sandbox: Sync {
    fn run(&self, script: &Path, src: &Path, g: &Grant) -> Run;
    fn describe(&self) -> Value;
}

/// `docker run --network none`, read-only root and /src, no capabilities, uid 65534.
pub struct Docker {
    pub image: String,
    pub image_id: String,
    pub timeout: Duration,
}

fn image(dockerfile: &str) -> String {
    format!(
        "janeway-sandbox:{}",
        &sha256_hex(dockerfile.as_bytes())[..12]
    )
}

/// The image tag `Docker::build` gives the built-in Dockerfile.
pub fn default_image() -> String {
    image(DOCKERFILE)
}

impl Docker {
    pub fn build(dockerfile: Option<&Path>, timeout: Duration) -> Result<Self> {
        let text = match dockerfile {
            Some(p) => std::fs::read_to_string(p)?,
            None => DOCKERFILE.to_string(),
        };
        let image = image(&text);
        let have = Command::new("docker")
            .args(["image", "inspect", &image])
            .stdout(Stdio::null())
            .stderr(Stdio::null())
            .status()?
            .success();
        // A custom build context can change without its Dockerfile changing, so rebuild it every time.
        if !have || dockerfile.is_some() {
            let mut c = Command::new("docker");
            c.args(["build", "-q", "-t", &image]);
            match dockerfile.and_then(Path::parent) {
                Some(dir) => c.args(["-f", "-"]).arg(if dir.as_os_str().is_empty() {
                    Path::new(".")
                } else {
                    dir
                }),
                None => c.arg("-"),
            };
            let mut c = c.stdin(Stdio::piped()).stdout(Stdio::null()).spawn()?;
            std::io::Write::write_all(c.stdin.as_mut().unwrap(), text.as_bytes())?;
            drop(c.stdin.take());
            if !c.wait()?.success() {
                bail!("docker build failed");
            }
        }
        let o = Command::new("docker")
            .args(["image", "inspect", "-f", "{{.Id}}", &image])
            .output()?;
        let image_id = String::from_utf8(o.stdout)?.trim().to_string();
        Ok(Docker {
            image,
            image_id,
            timeout,
        })
    }
}

impl Sandbox for Docker {
    fn run(&self, script: &Path, src: &Path, g: &Grant) -> Run {
        let t = self.timeout.as_secs();
        let name = format!("janeway-{}-{}", std::process::id(), unique_suffix());
        let mut c = Command::new("docker");
        c.args(["run", "--name", &name]);
        c.args([
            "--rm",
            "--network",
            "none",
            "--ipc",
            "none",
            "--read-only",
            "--memory",
            "1g",
            "--pids-limit",
            "256",
            "--cpus",
            "1",
            "--cap-drop",
            "ALL",
            "--security-opt",
            "no-new-privileges",
            "--user",
            "65534:65534",
            "--log-driver",
            "none",
            "--entrypoint",
            "timeout",
            "--workdir",
            "/tmp",
            "-e",
            "JANEWAY_SRC=/src",
            "-e",
            "HOME=/tmp",
            "-e",
            "PYTHONDONTWRITEBYTECODE=1",
            "-e",
            "LC_ALL=C.UTF-8",
            "-e",
            "TZ=UTC",
            "-e",
            "PYTHONHASHSEED=0",
        ]);
        if g.has("tmp") {
            c.args(["--tmpfs", "/tmp:rw,exec,size=256m"]);
        } else {
            c.args(["--tmpfs", "/tmp:ro,size=1m"]);
        }
        if g.has("src") {
            c.arg("--mount").arg(format!(
                "type=bind,source={},target=/src,readonly",
                src.display()
            ));
        }
        if let Some(seed) = g.seed.as_ref().filter(|_| g.has("seed")) {
            c.args(["-e", &format!("JANEWAY_SEED={seed}")]);
        }
        for (name, sock) in &g.tools {
            // Only a Unix socket is mounted, never a host file or directory; and --mount, unlike -v,
            // refuses a missing path instead of creating a directory there.
            let socket = std::fs::metadata(sock).is_ok_and(|m| {
                use std::os::unix::fs::FileTypeExt;
                m.file_type().is_socket()
            });
            if socket && g.has(&format!("tool:{name}")) {
                c.arg("--mount").arg(format!(
                    "type=bind,src={},dst=/run/janeway/{name}.sock",
                    sock.display()
                ));
            }
        }
        c.arg("--mount").arg(format!(
            "type=bind,source={},target=/check/check.py,readonly",
            script.display()
        ));
        c.args([
            &self.image,
            "-s",
            "KILL",
            &t.to_string(),
            "python3",
            "/check/check.py",
        ]);
        // The daemon owns the container, so killing the `docker run` client is not enough.
        // Bounded: a hung daemon must not hold the worker past the check's deadline.
        let rm = || {
            if let Ok(mut ch) = Command::new("docker")
                .args(["rm", "-f", &name])
                .stdout(Stdio::null())
                .stderr(Stdio::null())
                .spawn()
            {
                let end = Instant::now() + Duration::from_secs(30);
                while matches!(ch.try_wait(), Ok(None)) && Instant::now() < end {
                    std::thread::sleep(Duration::from_millis(100));
                }
                ch.kill().ok();
                ch.wait().ok();
            }
        };
        let mut r = run_cmd(c, self.timeout + Duration::from_secs(30), &rm);
        r.stderr = tail(&r.stderr, STDERR);
        r
    }
    fn describe(&self) -> Value {
        json!({"backend": "docker", "image": self.image, "image_id": self.image_id, "timeout": self.timeout.as_secs(), "network": "none"})
    }
}

fn unique_suffix() -> String {
    static N: std::sync::atomic::AtomicU64 = std::sync::atomic::AtomicU64::new(0);
    let n = N.fetch_add(1, std::sync::atomic::Ordering::Relaxed);
    sha256_hex(format!("{n} {:?}", std::time::SystemTime::now()).as_bytes())[..12].to_string()
}

/// Host subprocess. Not isolated: only for replaying checks already reviewed (CI).
pub struct Local {
    pub timeout: Duration,
}

impl Sandbox for Local {
    /// Honours `src` and `seed` only: the host has no membrane for /tmp or tools.
    fn run(&self, script: &Path, src: &Path, g: &Grant) -> Run {
        let tmp = std::env::temp_dir().join(format!(
            "janeway-local-{}",
            sha256_hex(format!("{}{:?}", script.display(), Instant::now()).as_bytes())
        ));
        std::fs::create_dir_all(&tmp).ok();
        let mut c = Command::new("python3");
        c.arg(script)
            .current_dir(&tmp)
            .env_clear()
            .env("PATH", std::env::var_os("PATH").unwrap_or_default())
            .env(
                "JANEWAY_SRC",
                if g.has("src") {
                    src
                } else {
                    Path::new("/nonexistent")
                },
            )
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .env("LC_ALL", "C.UTF-8")
            .env("TZ", "UTC")
            .env("PYTHONHASHSEED", "0")
            .env("HOME", &tmp);
        if let Some(seed) = g.seed.as_ref().filter(|_| g.has("seed")) {
            c.env("JANEWAY_SEED", seed);
        }
        let mut r = run_cmd(c, self.timeout, &|| {});
        std::fs::remove_dir_all(&tmp).ok();
        // Name paths as the Docker backend does, so stderr does not depend on where OUT is.
        for (p, as_docker) in [(script, "/check/check.py"), (src, "/src"), (&tmp, "/tmp")] {
            r.stderr = r.stderr.replace(&p.display().to_string(), as_docker);
        }
        // Clipped after renaming, so the kept text does not depend on path lengths either.
        r.stderr = tail(&r.stderr, STDERR);
        r
    }
    fn describe(&self) -> Value {
        json!({"backend": "local", "timeout": self.timeout.as_secs(), "network": "host"})
    }
}

/// What a snapshot holds: its manifest hash, its files with their hashes, and the paths it left
/// out with the reason (build or VCS directory, credential, symlink).
pub struct Snapshot {
    pub hash: String,
    pub files: Vec<(String, String)>,
    pub skipped: Vec<(String, &'static str)>,
}

/// Copies SRC into the run directory as a frozen snapshot and returns its sha256sum-style manifest.
/// Anything at or under `exclude` (the run directory) is skipped; copies are world-readable.
/// Files that hold what looks like a live credential stop the snapshot unless `allow_secrets`.
/// `frozen` copies a replayed run's src/ as it is: its screening happened when it was made.
pub fn snapshot(
    src: &Path,
    dst: &Path,
    exclude: &Path,
    allow_secrets: bool,
    frozen: bool,
) -> Result<Snapshot> {
    snapshot_excluding(src, dst, &[exclude], allow_secrets, frozen)
}

/// `snapshot`, also skipping anything at or under the existing paths in `exclude` that lie inside
/// SRC; one holding SRC itself would skip everything, so it is ignored.
pub fn snapshot_excluding(
    src: &Path,
    dst: &Path,
    exclude: &[&Path],
    allow_secrets: bool,
    frozen: bool,
) -> Result<Snapshot> {
    let mut files = Vec::new();
    let mut skipped = Vec::new();
    // Screened before anything is written, so a credential never reaches the run directory.
    let mut hits = (!allow_secrets && !frozen).then(Vec::new);
    let root = src
        .canonicalize()
        .with_context(|| format!("SRC {}", src.display()))?;
    if root.is_file() {
        let name = root.file_name().unwrap().to_string_lossy().to_string();
        if secret(&name) {
            bail!("{name} looks like a credential file; refusing to send it to models");
        }
        mkdir(dst)?;
        if let (Some(h), Some(k)) = (hits.as_mut(), token(&name)) {
            h.push(format!("a path that holds a {k}"));
        } else if let Some(h) = take(&root, &dst.join(&name), &name, &mut hits)? {
            files.push((name.clone(), h));
        }
    } else {
        let exclude: Vec<PathBuf> = exclude
            .iter()
            .filter(|e| e.exists())
            .map(|e| e.canonicalize())
            .collect::<std::io::Result<Vec<_>>>()?
            .into_iter()
            .filter(|e| !root.starts_with(e))
            .collect();
        mkdir(dst)?;
        if frozen {
            copy_tree(&root, &root, dst, &exclude, &mut files)?;
        } else {
            walk(
                &root,
                &root,
                dst,
                &exclude,
                &mut files,
                &mut skipped,
                &mut hits,
            )?;
        }
    }
    files.sort();
    skipped.sort();
    if let Some(mut hits) = hits {
        hits.sort();
        if !hits.is_empty() {
            std::fs::remove_dir_all(dst).ok();
            bail!(
                "SRC holds what look like live credentials, so it is not sent to models: {}. \
                 Remove them or pass --allow-secrets",
                hits.join(", ")
            );
        }
    }
    let manifest: String = files.iter().map(|(p, h)| format!("{h}  {p}\n")).collect();
    Ok(Snapshot {
        hash: sha256_hex(manifest.as_bytes()),
        files,
        skipped,
    })
}

/// The kind of the first well-known credential token in `text`, if any.
pub fn token(text: &str) -> Option<&'static str> {
    let b = text.as_bytes();
    let class = |c: u8, k: u8| match k {
        b'A' => c.is_ascii_uppercase() || c.is_ascii_digit(),
        b'w' => c.is_ascii_alphanumeric() || c == b'_' || c == b'-',
        _ => c.is_ascii_alphanumeric(),
    };
    // (prefix, kind, minimum run of class characters after the prefix, class)
    let kinds: [(&str, &str, usize, u8); 14] = [
        ("AKIA", "AWS access key", 16, b'A'),
        ("ASIA", "AWS access key", 16, b'A'),
        ("ghp_", "GitHub token", 36, b'a'),
        ("gho_", "GitHub token", 36, b'a'),
        ("ghs_", "GitHub token", 36, b'a'),
        ("ghu_", "GitHub token", 36, b'a'),
        ("ghr_", "GitHub token", 36, b'a'),
        ("github_pat_", "GitHub token", 40, b'w'),
        ("sk-or-v1-", "OpenRouter key", 40, b'a'),
        ("sk-ant-", "Anthropic key", 40, b'w'),
        ("xoxb-", "Slack token", 20, b'w'),
        ("xoxp-", "Slack token", 20, b'w'),
        ("xoxa-", "Slack token", 20, b'w'),
        ("AIza", "Google API key", 35, b'w'),
    ];
    for (pre, kind, n, k) in kinds {
        let mut from = 0;
        while let Some(i) = text[from..].find(pre) {
            let at = from + i;
            let start = at + pre.len();
            let run = b[start..].iter().take_while(|c| class(**c, k)).count();
            let edge = at == 0 || !b[at - 1].is_ascii_alphanumeric();
            if edge && run >= n {
                return Some(kind);
            }
            from = start;
        }
    }
    // A PEM header followed by key material, not just the words (a detector like this one has those).
    let pem = text.match_indices("-----BEGIN ").any(|(i, m)| {
        let rest = &text[i + m.len()..];
        let Some(end) = rest.find("-----") else {
            return false;
        };
        let label = &rest[..end];
        // A real newline, or the `\n` escape of a key kept in a JSON or env string.
        let next = |s: &str| -> Option<(usize, usize)> {
            [s.find('\n').map(|i| (i, 1)), s.find("\\n").map(|i| (i, 2))]
                .into_iter()
                .flatten()
                .min()
        };
        let line = |s: &str| s.trim_end_matches('\r').trim_end_matches("\\r").to_string();
        let mut body = next(&rest[end + 5..])
            .filter(|(i, _)| line(&rest[end + 5..end + 5 + i]).is_empty())
            .map(|(i, k)| &rest[end + 5 + i + k..]);
        // Traditional encrypted keys put `Proc-Type:` and `DEK-Info:` lines, then a blank line,
        // before the Base64 body.
        while let Some((i, k)) = body.and_then(next) {
            let b = body.unwrap();
            let l = line(&b[..i]);
            if l.is_empty() || l.contains(':') {
                body = Some(&b[i + k..]);
            } else {
                break;
            }
        }
        label.ends_with("PRIVATE KEY")
            && label.bytes().all(|c| c.is_ascii_uppercase() || c == b' ')
            && body.is_some_and(|b| {
                b.bytes()
                    .take_while(|c| c.is_ascii_alphanumeric() || b"+/=".contains(c))
                    .count()
                    >= 40
            })
    });
    if pem {
        return Some("private key");
    }
    None
}

const SKIP: [&str; 7] = [
    ".git",
    "target",
    "node_modules",
    ".venv",
    "__pycache__",
    ".lake",
    ".pytest_cache",
];

/// Directories that hold credentials as a whole.
const SECRET_DIRS: [&str; 5] = [".aws", ".ssh", ".gnupg", ".docker", ".kube"];

/// Sets a mode regardless of umask, so the sandbox user can read what it is given.
pub fn chmod(p: &Path, mode: u32) -> Result<()> {
    use std::os::unix::fs::PermissionsExt;
    std::fs::set_permissions(p, std::fs::Permissions::from_mode(mode))?;
    Ok(())
}

fn mkdir(p: &Path) -> Result<()> {
    std::fs::create_dir_all(p)?;
    chmod(p, 0o755)
}

/// Writes `b` to `to` with `from`'s executable bit.
fn write_as(from: &Path, to: &Path, b: &[u8]) -> Result<()> {
    use std::os::unix::fs::PermissionsExt;
    std::fs::write(to, b)?;
    let exec = std::fs::metadata(from)?.permissions().mode() & 0o111 != 0;
    std::fs::set_permissions(
        to,
        std::fs::Permissions::from_mode(if exec { 0o755 } else { 0o644 }),
    )?;
    Ok(())
}

/// Credential files are left out of the snapshot, so they never reach a model, a sandbox or a committed run.
fn secret(name: &str) -> bool {
    let lower = name.to_ascii_lowercase();
    lower == ".env"
        || lower.starts_with(".env.")
        || [
            ".netrc",
            ".npmrc",
            ".pypirc",
            ".git-credentials",
            ".htpasswd",
            ".pgpass",
            "id_rsa",
            "id_dsa",
            "id_ecdsa",
            "id_ed25519",
            "credentials",
            "credentials.json",
            "client_secret.json",
        ]
        .contains(&lower.as_str())
        || ["secrets.", "secret.", "service-account", "service_account"]
            .iter()
            .any(|p| lower.starts_with(p))
        || [
            ".pem",
            ".key",
            ".p12",
            ".pfx",
            ".jks",
            ".keystore",
            ".gpg",
            ".asc",
            ".ppk",
        ]
        .iter()
        .any(|e| lower.ends_with(e))
}

fn copy_tree(
    root: &Path,
    dir: &Path,
    dst: &Path,
    exclude: &[PathBuf],
    files: &mut Vec<(String, String)>,
) -> Result<()> {
    for e in std::fs::read_dir(dir)? {
        let p = e?.path();
        if exclude.iter().any(|e| p.starts_with(e)) {
            continue;
        }
        let rel = p.strip_prefix(root)?.to_string_lossy().to_string();
        if p.is_symlink() {
            bail!("frozen SRC holds a symlink: {rel}");
        } else if p.is_dir() {
            mkdir(&dst.join(&rel))?;
            copy_tree(root, &p, dst, exclude, files)?;
        } else {
            let h = take(&p, &dst.join(&rel), &rel, &mut None)?.unwrap_or_default();
            files.push((rel, h));
        }
    }
    Ok(())
}

/// Copies `p` to `to` from one read, so the bytes screened are the bytes written. None, and the
/// file noted in `hits`, when screening is on and it holds a credential; else the copy's hash.
fn take(p: &Path, to: &Path, rel: &str, hits: &mut Option<Vec<String>>) -> Result<Option<String>> {
    // A FIFO or device would block the read.
    if !std::fs::symlink_metadata(p)?.is_file() {
        bail!("{rel} is not a regular file");
    }
    let b = std::fs::read(p)?;
    if let Some(hits) = hits {
        if let Some(k) = token(&String::from_utf8_lossy(&b)) {
            hits.push(format!("{rel} ({k})"));
            return Ok(None);
        }
    }
    write_as(p, to, &b)?;
    Ok(Some(sha256_hex(&b)))
}

fn walk(
    root: &Path,
    dir: &Path,
    dst: &Path,
    exclude: &[PathBuf],
    files: &mut Vec<(String, String)>,
    skipped: &mut Vec<(String, &'static str)>,
    hits: &mut Option<Vec<String>>,
) -> Result<()> {
    let mut entries: Vec<PathBuf> = std::fs::read_dir(dir)?
        .filter_map(|e| e.ok().map(|e| e.path()))
        .collect();
    entries.sort();
    for p in entries {
        let name = p.file_name().unwrap().to_string_lossy().to_string();
        if exclude.iter().any(|e| p.starts_with(e)) {
            continue;
        }
        let rel = p.strip_prefix(root)?.to_string_lossy().to_string();
        // Paths reach the trace, the models and the checks, so they are screened too.
        if let (Some(h), Some(k)) = (hits.as_mut(), token(&rel)) {
            h.push(format!("a path that holds a {k}"));
            continue;
        }
        let why = if p.is_symlink() {
            Some("symlink")
        } else if p.is_dir() && SECRET_DIRS.contains(&name.as_str()) || secret(&name) {
            Some("credential")
        } else if p.is_dir() && SKIP.contains(&name.as_str()) {
            Some("build or VCS directory")
        } else if p.join("trace.txt").is_file()
            && (p.join("spec.json").is_file() || p.join("minds").is_dir())
        {
            // A past janeway run, finished or not: its frozen SRC and model transcripts are not this SRC.
            Some("janeway run bundle")
        } else {
            None
        };
        if let Some(why) = why {
            skipped.push((rel, why));
            continue;
        }
        if p.is_dir() {
            mkdir(&dst.join(&rel))?;
            walk(root, &p, dst, exclude, files, skipped, hits)?;
        } else if let Some(h) = take(&p, &dst.join(&rel), &rel, hits)? {
            files.push((rel, h));
        }
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn local_stderr_names_paths_as_docker_does() {
        let errs: Vec<String> = ["a", "b"]
            .iter()
            .map(|n| {
                let d = std::env::temp_dir().join(format!("janeway-test-paths-{n}"));
                std::fs::create_dir_all(&d).unwrap();
                let script = d.join("check.py");
                std::fs::write(
                    &script,
                    "import os, sys\nsys.exit(__file__ + ' ' + os.environ['JANEWAY_SRC'])\n",
                )
                .unwrap();
                let r = Local {
                    timeout: Duration::from_secs(10),
                }
                .run(&script, &d, &Grant::legacy());
                std::fs::remove_dir_all(&d).ok();
                r.stderr
            })
            .collect();
        assert_eq!(errs[0], errs[1]);
        assert!(errs[0].contains("/check/check.py /src"), "{}", errs[0]);
    }

    #[test]
    fn local_timeout_kills_launched_programs() {
        let d = std::env::temp_dir().join("janeway-test-timeout");
        std::fs::create_dir_all(&d).unwrap();
        let script = d.join("c.py");
        std::fs::write(
            &script,
            "import subprocess, time\nsubprocess.Popen(['sleep', '30'])\ntime.sleep(30)\n",
        )
        .unwrap();
        let t0 = Instant::now();
        let r = Local {
            timeout: Duration::from_secs(1),
        }
        .run(&script, &d, &Grant::legacy());
        assert_eq!(r.verdict, Verdict::Error);
        assert!(t0.elapsed() < Duration::from_secs(10));
    }

    #[test]
    fn tokens_and_credential_names() {
        assert_eq!(
            token(&format!("k = 'AKIA{}'", "ABCDEFGHIJKLMNOP")),
            Some("AWS access key")
        );
        assert_eq!(token("AKIA is a prefix"), None);
        assert_eq!(
            token(&format!("SLACK=xoxp-{}", "1234-".repeat(6))),
            Some("Slack token")
        );
        assert_eq!(
            token(&format!("t=ghp_{}", "a1".repeat(18))),
            Some("GitHub token")
        );
        for p in ["ghu_", "ghr_"] {
            assert_eq!(
                token(&format!("t={p}{}", "a1".repeat(18))),
                Some("GitHub token")
            );
        }
        let pem = format!(
            "-----BEGIN OPENSSH PRIVATE KEY-----\n{}\n",
            "b3Bl".repeat(16)
        );
        assert_eq!(token(&pem), Some("private key"));
        let json = format!(
            r#"{{"key": "-----BEGIN RSA PRIVATE KEY-----\n{}\n"}}"#,
            "MIIE".repeat(16)
        );
        assert_eq!(token(&json), Some("private key"));
        let enc =
            "Proc-Type: 4,ENCRYPTED\nDEK-Info: AES-128-CBC,0123456789ABCDEF0123456789ABCDEF\n\n";
        let real = format!(
            "-----BEGIN RSA PRIVATE KEY-----\n{enc}{}\n",
            "MIIE".repeat(16)
        );
        assert_eq!(token(&real), Some("private key"));
        assert_eq!(token(&real.replace('\n', "\\n")), Some("private key"));
        assert_eq!(token(&real.replace('\n', "\r\n")), Some("private key"));
        assert_eq!(token("-----BEGIN OPENSSH PRIVATE KEY-----"), None);
        for src in [include_str!("sandbox.rs"), include_str!("main.rs")] {
            assert_eq!(token(src), None);
        }
        assert_eq!(token("def encode(s): return s"), None);
        for n in [
            "credentials.json",
            "secrets.yaml",
            "id_dsa",
            ".git-credentials",
            "a.jks",
        ] {
            assert!(secret(n), "{n}");
        }
        assert!(!secret("rle.py") && !secret("keys.rs"));
    }

    #[test]
    fn snapshot_records_what_it_leaves_out() {
        let d = std::env::temp_dir().join(format!("janeway-snap-{}", std::process::id()));
        std::fs::remove_dir_all(&d).ok();
        std::fs::create_dir_all(d.join("in/runs")).unwrap();
        std::fs::create_dir_all(d.join("in/.aws")).unwrap();
        std::fs::write(d.join("in/runs/a.txt"), "kept").unwrap();
        std::fs::write(d.join("in/.aws/credentials"), "x").unwrap();
        std::fs::write(d.join("in/secrets.yaml"), "x").unwrap();
        std::os::unix::fs::symlink("/etc/passwd", d.join("in/link")).unwrap();
        // A run that failed before writing spec.json still holds model transcripts.
        std::fs::create_dir_all(d.join("in/old/minds")).unwrap();
        std::fs::write(d.join("in/old/trace.txt"), "x").unwrap();
        std::fs::write(d.join("in/old/minds/a.json"), "x").unwrap();
        std::fs::create_dir_all(d.join("out")).unwrap();
        let s = snapshot(
            &d.join("in"),
            &d.join("out/src"),
            &d.join("out"),
            false,
            false,
        )
        .unwrap();
        assert_eq!(s.files.len(), 1);
        assert_eq!(s.files[0].0, "runs/a.txt");
        let why: Vec<_> = s.skipped.iter().map(|(p, w)| format!("{p}:{w}")).collect();
        assert_eq!(
            why,
            [
                ".aws:credential",
                "link:symlink",
                "old:janeway run bundle",
                "secrets.yaml:credential"
            ]
        );
        std::fs::write(
            d.join("in/runs/a.txt"),
            format!("AKIA{}", "ABCDEFGHIJKLMNOP"),
        )
        .unwrap();
        std::fs::remove_dir_all(d.join("out/src")).unwrap();
        assert!(
            snapshot(
                &d.join("in"),
                &d.join("out/src"),
                &d.join("out"),
                false,
                false
            )
            .is_err()
        );
        assert!(
            snapshot(
                &d.join("in"),
                &d.join("out/src"),
                &d.join("out"),
                true,
                false
            )
            .is_ok()
        );
        std::fs::write(d.join("in/runs/a.txt"), "kept").unwrap();
        std::fs::write(d.join(format!("in/AKIA{}", "ABCDEFGHIJKLMNOP")), "x").unwrap();
        std::fs::remove_dir_all(d.join("out/src")).unwrap();
        let named = snapshot(
            &d.join("in"),
            &d.join("out/src"),
            &d.join("out"),
            false,
            false,
        );
        assert!(named.is_err());
        std::fs::remove_file(d.join(format!("in/AKIA{}", "ABCDEFGHIJKLMNOP"))).unwrap();
        std::fs::remove_dir_all(d.join("out/src")).ok();
        let link = d.join(format!("in/AKIA{}", "ABCDEFGHIJKLMNOQ"));
        std::os::unix::fs::symlink("/etc/passwd", link).unwrap();
        let skipped = snapshot(
            &d.join("in"),
            &d.join("out/src"),
            &d.join("out"),
            false,
            false,
        );
        assert!(skipped.is_err());
        std::fs::remove_file(d.join(format!("in/AKIA{}", "ABCDEFGHIJKLMNOQ"))).unwrap();
        std::fs::remove_dir_all(d.join("out/src")).ok();
        std::fs::create_dir_all(d.join(format!("in/AKIA{}", "ABCDEFGHIJKLMNOR"))).unwrap();
        let dir = snapshot(
            &d.join("in"),
            &d.join("out/src"),
            &d.join("out"),
            false,
            false,
        );
        assert!(dir.is_err());
        std::fs::remove_dir(d.join(format!("in/AKIA{}", "ABCDEFGHIJKLMNOR"))).unwrap();
        std::fs::remove_dir_all(d.join("out/src")).ok();
        std::fs::create_dir_all(d.join("in/cache")).unwrap();
        std::fs::write(d.join("in/cache/x.json"), "{}").unwrap();
        let ex = [d.join("out"), d.join("in/cache")];
        let s = snapshot_excluding(
            &d.join("in"),
            &d.join("out/src"),
            &[&ex[0], &ex[1]],
            false,
            false,
        )
        .unwrap();
        assert!(!s.files.is_empty() && s.files.iter().all(|(p, _)| !p.starts_with("cache")));
        std::fs::remove_dir_all(d.join("out/src")).ok();
        let ex = [d.join("out"), d.clone()];
        let s = snapshot_excluding(
            &d.join("in"),
            &d.join("out/src"),
            &[&ex[0], &ex[1]],
            false,
            false,
        )
        .unwrap();
        assert!(s.files.iter().any(|(p, _)| p.starts_with("cache")));
        std::fs::remove_dir_all(&d).ok();
    }

    #[test]
    fn local_exit_kills_leftover_programs() {
        let d = std::env::temp_dir().join("janeway-test-leftover");
        std::fs::create_dir_all(&d).unwrap();
        let script = d.join("c.py");
        std::fs::write(
            &script,
            "import subprocess\nsubprocess.Popen(['sleep', '30'])\nprint('{\"verdict\": \"pass\"}')\n",
        )
        .unwrap();
        let t0 = Instant::now();
        let r = Local {
            timeout: Duration::from_secs(20),
        }
        .run(&script, &d, &Grant::legacy());
        assert_eq!(r.verdict, Verdict::Pass);
        assert!(t0.elapsed() < Duration::from_secs(10));
    }

    #[test]
    fn last_json_line_decides() {
        assert_eq!(
            parse_output("noise\n{\"verdict\": \"pass\"}\n").0,
            Verdict::Pass
        );
        assert_eq!(
            parse_output("{\"verdict\": \"pass\"}\n{\"verdict\": \"fail\", \"witness\": 1}").0,
            Verdict::Fail
        );
        assert_eq!(parse_output("{\"verdict\": \"maybe\"}").0, Verdict::Error);
        assert_eq!(parse_output("Traceback").0, Verdict::Error);
    }
}
