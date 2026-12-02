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

fn tail(s: &[u8], n: usize) -> String {
    let s = String::from_utf8_lossy(s);
    let c: Vec<char> = s.chars().collect();
    c[c.len().saturating_sub(n)..].iter().collect()
}

/// Kills the process group led by `pid`, so programs a check launched cannot hold its pipes open.
fn kill_group(pid: u32) {
    Command::new("kill")
        .args(["-KILL", "--", &format!("-{pid}")])
        .stderr(Stdio::null())
        .status()
        .ok();
}

fn run_cmd(mut cmd: Command, timeout: Duration) -> Run {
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
    loop {
        match child.try_wait() {
            Ok(Some(_)) => break,
            Ok(None) if t0.elapsed() > timeout => {
                kill_group(child.id());
                child.wait().ok();
                timed_out = true;
                break;
            }
            Ok(None) => std::thread::sleep(Duration::from_millis(20)),
            Err(_) => break,
        }
    }
    kill_group(child.id());
    let (out, err) = (ho.join().unwrap_or_default(), he.join().unwrap_or_default());
    let seconds = (t0.elapsed().as_secs_f64() * 1000.0).round() / 1000.0;
    if timed_out {
        return Run {
            verdict: Verdict::Error,
            witness: json!("timeout"),
            stderr: tail(&err, 600),
            seconds,
        };
    }
    let (verdict, witness) = parse_output(&String::from_utf8_lossy(&out));
    Run {
        verdict,
        witness,
        stderr: tail(&err, 600),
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

pub trait Sandbox: Sync {
    fn run(&self, script: &Path, src: &Path) -> Run;
    fn describe(&self) -> Value;
}

/// `docker run --network none`, read-only root and /src, no capabilities, uid 65534.
pub struct Docker {
    pub image: String,
    pub image_id: String,
    pub timeout: Duration,
}

impl Docker {
    pub fn build(dockerfile: Option<&Path>, timeout: Duration) -> Result<Self> {
        let text = match dockerfile {
            Some(p) => std::fs::read_to_string(p)?,
            None => DOCKERFILE.to_string(),
        };
        let image = format!("janeway-sandbox:{}", &sha256_hex(text.as_bytes())[..12]);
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
    fn run(&self, script: &Path, src: &Path) -> Run {
        let t = self.timeout.as_secs();
        let mut c = Command::new("docker");
        c.args([
            "run",
            "--rm",
            "--network",
            "none",
            "--read-only",
            "--tmpfs",
            "/tmp:rw,exec,size=256m",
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
        ]);
        c.arg("-v").arg(format!("{}:/src:ro", src.display()));
        c.arg("-v")
            .arg(format!("{}:/check/check.py:ro", script.display()));
        c.args([
            &self.image,
            "-s",
            "KILL",
            &t.to_string(),
            "python3",
            "/check/check.py",
        ]);
        run_cmd(c, self.timeout + Duration::from_secs(30))
    }
    fn describe(&self) -> Value {
        json!({"backend": "docker", "image": self.image, "image_id": self.image_id, "timeout": self.timeout.as_secs(), "network": "none"})
    }
}

/// Host subprocess. Not isolated: only for replaying checks already reviewed (CI).
pub struct Local {
    pub timeout: Duration,
}

impl Sandbox for Local {
    fn run(&self, script: &Path, src: &Path) -> Run {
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
            .env("JANEWAY_SRC", src)
            .env("PYTHONDONTWRITEBYTECODE", "1")
            .env("HOME", &tmp);
        let r = run_cmd(c, self.timeout);
        std::fs::remove_dir_all(&tmp).ok();
        r
    }
    fn describe(&self) -> Value {
        json!({"backend": "local", "timeout": self.timeout.as_secs(), "network": "host"})
    }
}

/// Copies SRC into the run directory as a frozen snapshot and returns its sha256sum-style manifest.
/// Anything at or under `exclude` (the run directory) is skipped; copies are world-readable.
pub fn snapshot(src: &Path, dst: &Path, exclude: &Path) -> Result<(String, Vec<(String, String)>)> {
    let mut files = Vec::new();
    let root = src
        .canonicalize()
        .with_context(|| format!("SRC {}", src.display()))?;
    if root.is_file() {
        let name = root.file_name().unwrap().to_string_lossy().to_string();
        if secret(&name) {
            bail!("{name} looks like a credential file; refusing to send it to models");
        }
        mkdir(dst)?;
        copy(&root, &dst.join(&name))?;
        files.push((name.clone(), sha256_hex(&std::fs::read(dst.join(&name))?)));
    } else {
        let exclude = exclude.canonicalize()?;
        mkdir(dst)?;
        walk(&root, &root, dst, &exclude, &mut files)?;
    }
    files.sort();
    let manifest: String = files.iter().map(|(p, h)| format!("{h}  {p}\n")).collect();
    Ok((sha256_hex(manifest.as_bytes()), files))
}

const SKIP: [&str; 8] = [
    ".git",
    "target",
    "node_modules",
    ".venv",
    "__pycache__",
    ".lake",
    "runs",
    ".pytest_cache",
];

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

fn copy(from: &Path, to: &Path) -> Result<()> {
    use std::os::unix::fs::PermissionsExt;
    std::fs::copy(from, to)?;
    let exec = std::fs::metadata(from)?.permissions().mode() & 0o111 != 0;
    std::fs::set_permissions(
        to,
        std::fs::Permissions::from_mode(if exec { 0o755 } else { 0o644 }),
    )?;
    Ok(())
}

/// Credential files are left out of the snapshot, so they never reach a model, a sandbox or a committed run.
fn secret(name: &str) -> bool {
    name == ".env"
        || name.starts_with(".env.")
        || [
            ".netrc",
            ".npmrc",
            ".pypirc",
            "id_rsa",
            "id_ecdsa",
            "id_ed25519",
        ]
        .contains(&name)
        || [".pem", ".key", ".p12", ".pfx"]
            .iter()
            .any(|e| name.ends_with(e))
}

fn walk(
    root: &Path,
    dir: &Path,
    dst: &Path,
    exclude: &Path,
    files: &mut Vec<(String, String)>,
) -> Result<()> {
    let mut entries: Vec<PathBuf> = std::fs::read_dir(dir)?
        .filter_map(|e| e.ok().map(|e| e.path()))
        .collect();
    entries.sort();
    for p in entries {
        let name = p.file_name().unwrap().to_string_lossy().to_string();
        if SKIP.contains(&name.as_str())
            || secret(&name)
            || p.is_symlink()
            || p.starts_with(exclude)
        {
            continue;
        }
        if p.is_dir() {
            mkdir(&dst.join(p.strip_prefix(root)?))?;
            walk(root, &p, dst, exclude, files)?;
        } else {
            let rel = p.strip_prefix(root)?.to_string_lossy().to_string();
            let to = dst.join(&rel);
            copy(&p, &to)?;
            files.push((rel, sha256_hex(&std::fs::read(&to)?)));
        }
    }
    Ok(())
}

#[cfg(test)]
mod tests {
    use super::*;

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
        .run(&script, &d);
        assert_eq!(r.verdict, Verdict::Error);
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
