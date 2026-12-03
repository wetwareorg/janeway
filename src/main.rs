mod bit1;
mod fol;
mod git1;
mod grounding;
mod membrane;
mod mind;
mod mutate;
mod pipeline;
mod protocol2;
mod queue;
mod rule;
mod sandbox;
mod trace;

use anyhow::{Context, Result};
use clap::{Parser, Subcommand};
use std::path::PathBuf;
use std::time::Duration;

#[derive(Parser)]
#[command(
    name = "janeway",
    about = "describe → falsify → verify → redescribe any program"
)]
struct Cli {
    #[command(subcommand)]
    cmd: Cmd,
}

#[derive(Subcommand)]
enum Cmd {
    /// Run the pipeline on SRC (a file or directory) and write SPEC* to OUT.
    Run {
        src: PathBuf,
        #[arg(long)]
        out: PathBuf,
        #[arg(long, default_value = "~x-ai/grok-latest")]
        generator: String,
        #[arg(long, default_value = "~google/gemini-pro-latest")]
        critic: String,
        /// docker (network none) or local (no isolation; for replaying reviewed checks).
        #[arg(long, default_value = "docker")]
        sandbox: String,
        /// Dockerfile for the check universe; defaults to container/Dockerfile.
        #[arg(long)]
        dockerfile: Option<PathBuf>,
        /// Directory of stored model calls; defaults to OUT/minds.
        #[arg(long)]
        minds: Option<PathBuf>,
        /// Use only stored model calls.
        #[arg(long)]
        replay: bool,
        /// Directory holding charter-generator.md and charter-critic.md (e.g. a past run); defaults to charters/.
        #[arg(long)]
        charters: Option<PathBuf>,
        /// Persona harness worn by both minds: a directory with generator.md and critic.md, or
        /// "none"; defaults to the built-in harnesses/ distilled from frontier models.
        #[arg(long)]
        harness: Option<String>,
        /// OpenAI-compatible chat completions base URL (OpenRouter, vLLM, llama.cpp, Ollama, ...).
        #[arg(long, default_value = mind::OPENROUTER)]
        api_base: String,
        /// Environment variable holding the API key for --api-base.
        #[arg(long, default_value = "OPENROUTER_KEY")]
        api_key_env: String,
        #[arg(long, default_value_t = 4)]
        jobs: usize,
        /// Seconds one check may run; a mutant that outlasts it counts as killed.
        #[arg(long, default_value_t = 300)]
        timeout: u64,
        #[arg(long, default_value_t = 12)]
        max_claims: usize,
        /// Rounds of describe → falsify → verify; each later round refines the claims refuted before it.
        #[arg(long, default_value_t = 1)]
        rounds: usize,
        /// Seconds one model request may take.
        #[arg(long, default_value_t = 900)]
        model_timeout: u64,
        /// JSON build profile (compilers, flags, runtimes, undefined-behaviour policy); defaults to charters/profile.json.
        #[arg(long)]
        profile: Option<PathBuf>,
        /// Send SRC to the models even if it holds what look like live credentials.
        #[arg(long)]
        allow_secrets: bool,
        /// 3 for new runs; 1 and 2 only to reproduce older runs.
        #[arg(long, default_value_t = 3)]
        protocol: u8,
    },
    /// Rerun a finished run from its frozen SRC, charters, profile and stored model calls, offline,
    /// and compare: protocol 2 runs must reproduce the trace head, protocol 1 runs spec.json.
    Replay {
        run: PathBuf,
        #[arg(long)]
        out: PathBuf,
        /// docker (default) or local; the trace head matches only on the backend the run used.
        #[arg(long)]
        sandbox: Option<String>,
        #[arg(long)]
        dockerfile: Option<PathBuf>,
        #[arg(long, default_value_t = 4)]
        jobs: usize,
        /// Protocol 2: require the exact trace head, not only the same SPEC*.
        #[arg(long)]
        exact: bool,
        /// Endpoint a protocol 1 run was recorded through; its trace does not say (default OpenRouter).
        #[arg(long)]
        api_base: Option<String>,
    },
    /// Re-check a finished run: hash chain, file hashes, pins, the decision rule and SPEC*.
    Audit { run: PathBuf },
    /// Parse a first-order formula and print its canonical form and assembly index.
    Fol { formula: String },
    /// Join independently observed protocol 3 runs of one SRC: the union of their git/1 trace
    /// graphs, and each claim decided over every observer's outcomes.
    Join {
        #[arg(required = true)]
        runs: Vec<PathBuf>,
    },
    /// Issue a fresh bit/1 challenge from a submission queue.
    Challenge {
        #[arg(long)]
        queue: PathBuf,
    },
    /// Mint a bit/1 stamp (scope janeway.submit) over a protocol 3 run's trace root.
    Mint {
        run: PathBuf,
        #[arg(long)]
        challenge: String,
        #[arg(long, default_value_t = 16)]
        bits: u8,
    },
    /// Admit a protocol 3 run to a queue if its stamp is fresh and strong enough.
    Admit {
        run: PathBuf,
        #[arg(long)]
        queue: PathBuf,
        /// The stamp, JSON.
        #[arg(long)]
        stamp: PathBuf,
        /// The least work the queue accepts.
        #[arg(long, default_value_t = 16)]
        bits: u8,
    },
}

struct Setup {
    src: PathBuf,
    out: PathBuf,
    minds: PathBuf,
    generator: String,
    critic: String,
    gen_charter: String,
    critic_charter: String,
    sandbox: String,
    dockerfile: Option<PathBuf>,
    replay: bool,
    jobs: usize,
    timeout: u64,
    max_claims: usize,
    rounds: usize,
    model_timeout: u64,
    profile: String,
    allow_secrets: bool,
    protocol: u8,
    skipped: Option<Vec<(String, String)>>,
    reviewed: Option<PathBuf>,
    entropy: Option<String>,
    api_base: String,
    key_env: String,
}

/// `p` with symlinks resolved, though its last components need not exist yet.
fn resolved(p: &std::path::Path) -> Result<PathBuf> {
    let a = std::path::absolute(p)?;
    let mut base = a.as_path();
    let mut rest = vec![];
    while !base.exists() {
        let (Some(name), Some(up)) = (base.file_name(), base.parent()) else {
            break;
        };
        rest.push(name);
        base = up;
    }
    let mut r = base.canonicalize()?;
    r.extend(rest.into_iter().rev());
    Ok(r)
}

fn go(s: Setup) -> Result<serde_json::Value> {
    // The endpoint is pinned in the trace, so it must not carry a credential.
    let host = s.api_base.split_once("://").map_or("", |(_, r)| r);
    if host.split('/').next().unwrap_or("").contains('@')
        || s.api_base.contains(['?', '#'])
        || sandbox::token(&s.api_base).is_some()
    {
        anyhow::bail!(
            "--api-base must not hold credentials or a query; pass the key in --api-key-env"
        );
    }
    let archive = s.out.join("minds");
    let mind = |role, model: String, charter: &str, max_tokens| mind::Mind {
        role,
        model,
        charter: charter.to_string(),
        dir: s.minds.clone(),
        archive: archive.clone(),
        replay: s.replay,
        max_tokens,
        protocol: s.protocol,
        timeout: Duration::from_secs(s.model_timeout),
        api_base: s.api_base.clone(),
        key_env: s.key_env.clone(),
    };
    let t = Duration::from_secs(s.timeout);
    let sandbox: Box<dyn sandbox::Sandbox> = match s.sandbox.as_str() {
        "docker" => Box::new(sandbox::Docker::build(s.dockerfile.as_deref(), t)?),
        "local" => Box::new(sandbox::Local { timeout: t }),
        x => anyhow::bail!("unknown sandbox {x}"),
    };
    pipeline::run(pipeline::Config {
        src: s.src,
        out: s.out,
        generator: mind("generator", s.generator, &s.gen_charter, 16000),
        critic: mind("critic", s.critic, &s.critic_charter, 32000),
        sandbox,
        jobs: s.jobs,
        max_claims: s.max_claims,
        protocol: s.protocol,
        rounds: s.rounds,
        profile: s.profile,
        allow_secrets: s.allow_secrets,
        skipped: s.skipped,
        reviewed: s.reviewed,
        entropy: s.entropy,
    })
}

fn main() -> Result<()> {
    match Cli::parse().cmd {
        Cmd::Run {
            src,
            out,
            generator,
            critic,
            sandbox,
            dockerfile,
            minds,
            replay,
            charters,
            harness,
            api_base,
            api_key_env,
            jobs,
            timeout,
            max_claims,
            rounds,
            model_timeout,
            profile,
            allow_secrets,
            protocol,
        } => {
            if charters.is_some() && harness.is_some() {
                anyhow::bail!("--charters already holds the harness the run wore; drop --harness");
            }
            let charter = |role: &str, built_in: &str, persona: &str| -> Result<String> {
                if let Some(d) = &charters {
                    return Ok(std::fs::read_to_string(
                        d.join(format!("charter-{role}.md")),
                    )?);
                }
                let persona = match harness.as_deref() {
                    None => persona.to_string(),
                    Some("none") => return Ok(built_in.to_string()),
                    Some(d) => {
                        std::fs::read_to_string(PathBuf::from(d).join(format!("{role}.md")))?
                    }
                };
                Ok(pipeline::wear(built_in, &persona))
            };
            let profile = match profile {
                Some(p) => std::fs::read_to_string(p)?,
                None => protocol2::PROFILE.to_string(),
            };
            if let Some(m) = &minds {
                let (m, o) = (resolved(m)?, resolved(&out)?);
                if m.starts_with(&o) && m != o.join("minds") {
                    anyhow::bail!("--minds inside --out must be OUT/minds, or the run won't audit");
                }
            }
            let r = go(Setup {
                minds: minds.unwrap_or_else(|| out.join("minds")),
                src,
                out: out.clone(),
                generator,
                critic,
                gen_charter: charter(
                    "generator",
                    pipeline::GENERATOR,
                    pipeline::GENERATOR_HARNESS,
                )?,
                critic_charter: charter("critic", pipeline::CRITIC, pipeline::CRITIC_HARNESS)?,
                sandbox,
                dockerfile,
                replay,
                jobs,
                timeout,
                max_claims,
                rounds,
                model_timeout,
                profile,
                allow_secrets,
                protocol,
                skipped: None,
                reviewed: None,
                entropy: None,
                api_base,
                key_env: api_key_env,
            })?;
            let md = std::fs::read_to_string(out.join("SPEC.md"))?;
            let shown: String = md
                .chars()
                .filter(|c| !c.is_control() || *c == '\n' || *c == '\t')
                .collect();
            println!("{shown}");
            eprintln!("trace head {}", r["head"].as_str().unwrap_or(""));
        }
        Cmd::Replay {
            run,
            out,
            sandbox,
            dockerfile,
            jobs,
            exact,
            api_base,
        } => {
            if resolved(&out)?.starts_with(run.canonicalize()?) {
                anyhow::bail!("--out must be outside the replayed run, which must stay unchanged");
            }
            let (head, ev) = trace::read(&run.join("trace.txt"))?;
            let r = &ev.first().context("empty trace")?.clone();
            let image = r["sandbox"]["image"].as_str();
            if sandbox.as_deref().unwrap_or("docker") == "docker"
                && dockerfile.is_none()
                && image.is_some_and(|i| i != sandbox::default_image())
            {
                anyhow::bail!(
                    "replay: the run used a custom image ({}); pass its --dockerfile",
                    image.unwrap()
                );
            }
            // Checks load SRC: the frozen copy must be the one the run recorded before any runs.
            let scratch = std::env::temp_dir().join(format!(
                "janeway-src-{}-{}",
                std::process::id(),
                std::time::SystemTime::now()
                    .duration_since(std::time::UNIX_EPOCH)?
                    .as_nanos()
            ));
            // Fresh and private: `create` fails on an existing path, so nothing planted is followed.
            std::os::unix::fs::DirBuilderExt::mode(&mut std::fs::DirBuilder::new(), 0o700)
                .create(&scratch)?;
            // Copied one level down: `snapshot` opens its destination to the sandbox user.
            let snap =
                sandbox::snapshot(&run.join("src"), &scratch.join("src"), &scratch, true, true);
            std::fs::remove_dir_all(&scratch).ok();
            if Some(snap?.hash.as_str()) != r["src"].as_str() {
                anyhow::bail!("replay: src/ does not match the SRC hash in the trace");
            }
            let protocol = r["protocol"].as_u64().unwrap_or(1) as u8;
            let s = |v: &serde_json::Value| v.as_str().unwrap_or("").to_string();
            let skipped = r["coverage"]["skipped"].as_array().map(|a| {
                a.iter()
                    .map(|k| (s(&k["path"]), s(&k["why"])))
                    .collect::<Vec<_>>()
            });
            let read = |f: &str| std::fs::read_to_string(run.join(f));
            // Protocol 1 did not record --max-claims; its describe request still states it.
            let legacy_max = || -> Option<usize> {
                let req = ev.iter().find(|e| e["e"] == "describe")?["request"].as_str()?;
                let call: serde_json::Value = serde_json::from_slice(
                    &std::fs::read(run.join("minds").join(format!("{req}.json"))).ok()?,
                )
                .ok()?;
                let user = call["request"]["messages"][1]["content"].as_str()?;
                user.split("[<at most ")
                    .nth(1)?
                    .split(' ')
                    .next()?
                    .parse()
                    .ok()
            };
            let got = go(Setup {
                src: run.join("src"),
                out: out.clone(),
                minds: run.join("minds"),
                generator: s(&r["generator"]["model"]),
                critic: s(&r["critic"]["model"]),
                gen_charter: read("charter-generator.md")?,
                critic_charter: read("charter-critic.md")?,
                // Never take isolation from the bundle: its stored critic replies are its checks.
                sandbox: sandbox.unwrap_or_else(|| "docker".into()),
                dockerfile,
                replay: true,
                reviewed: Some(run.join("checks")),
                // Replay is offline; the endpoint still shapes the request bodies and the pins.
                api_base: r["generator"]["api_base"]
                    .as_str()
                    .map(String::from)
                    .or(api_base)
                    .unwrap_or_else(|| mind::OPENROUTER.into()),
                key_env: "OPENROUTER_KEY".into(),
                jobs,
                timeout: r["sandbox"]["timeout"].as_u64().unwrap_or(60),
                max_claims: r["max_claims"]
                    .as_u64()
                    .map(|n| n as usize)
                    .or_else(legacy_max)
                    .unwrap_or(12),
                rounds: r["rounds"].as_u64().unwrap_or(1) as usize,
                model_timeout: 900,
                profile: if protocol >= 2 {
                    read("profile.json")?
                } else {
                    protocol2::PROFILE.to_string()
                },
                allow_secrets: r["allow_secrets"].as_bool().unwrap_or(true),
                protocol,
                skipped,
                entropy: r["entropy"].as_str().map(String::from),
            })?;
            let spec_same =
                std::fs::read(run.join("spec.json"))? == std::fs::read(out.join("spec.json"))?;
            if protocol >= 2 && got["head"] == head.as_str() && spec_same {
                println!(
                    "replay of {} matches (protocol {protocol}, trace head)",
                    run.display()
                );
            } else if spec_same && (protocol < 2 || !exact) {
                println!(
                    "replay of {} matches (protocol {protocol}, spec.json)",
                    run.display()
                );
                if protocol >= 2 {
                    // Checks are untrusted programs: a mutant with undefined behaviour may crash on
                    // one host and hang on another. The outcomes, and so SPEC*, still agree.
                    let runs = |e: &[serde_json::Value]| {
                        e.iter()
                            .filter(|e| e["e"] == "exec")
                            .map(|e| {
                                (
                                    (e["check"].to_string(), e["universe"].to_string()),
                                    e["run"].clone(),
                                )
                            })
                            .collect::<std::collections::BTreeMap<_, _>>()
                    };
                    let now = runs(&trace::read(&out.join("trace.txt"))?.1);
                    for ((c, u), r) in runs(&ev) {
                        if now.get(&(c.clone(), u.clone())) != Some(&r) {
                            eprintln!("  execution {c} {u} differs from the recorded one");
                        }
                    }
                    eprintln!(
                        "trace head {} differs (recorded {head}); --exact requires it",
                        got["head"].as_str().unwrap_or("")
                    );
                }
            } else {
                anyhow::bail!(
                    "replay of {} differs: trace head {} (recorded {head}), spec.json {}",
                    run.display(),
                    got["head"].as_str().unwrap_or(""),
                    if spec_same { "same" } else { "differs" }
                );
            }
        }
        Cmd::Audit { run } => {
            println!("{}", serde_json::to_string_pretty(&pipeline::audit(&run)?)?)
        }
        Cmd::Join { runs } => {
            let rs: Vec<&std::path::Path> = runs.iter().map(PathBuf::as_path).collect();
            println!("{}", serde_json::to_string_pretty(&queue::join(&rs)?)?)
        }
        Cmd::Challenge { queue: q } => println!("{}", queue::challenge(&q)?),
        Cmd::Mint {
            run,
            challenge,
            bits,
        } => println!(
            "{}",
            serde_json::to_string(&queue::mint(&run, &challenge, bits)?)?
        ),
        Cmd::Admit {
            run,
            queue: q,
            stamp,
            bits,
        } => {
            let st: serde_json::Value = serde_json::from_slice(&std::fs::read(stamp)?)?;
            println!(
                "{}",
                serde_json::to_string_pretty(&queue::admit(&q, &run, &st, bits)?)?
            )
        }
        Cmd::Fol { formula } => {
            let f = fol::parse_closed(&formula).map_err(anyhow::Error::msg)?;
            let mut sig = Default::default();
            fol::signature(&f, &mut sig).map_err(anyhow::Error::msg)?;
            println!(
                "{}\nassembly index {}",
                fol::canon(&f),
                fol::assembly_index(&f)
            );
        }
    }
    Ok(())
}
