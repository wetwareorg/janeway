mod fol;
mod mind;
mod pipeline;
mod rule;
mod sandbox;
mod trace;

use anyhow::Result;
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
        #[arg(long, default_value_t = 60)]
        timeout: u64,
        #[arg(long, default_value_t = 12)]
        max_claims: usize,
    },
    /// Re-check a finished run: hash chain, file hashes, pins, the decision rule and SPEC*.
    Audit { run: PathBuf },
    /// Parse a first-order formula and print its canonical form and assembly index.
    Fol { formula: String },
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
        } => {
            let minds = minds.unwrap_or_else(|| out.join("minds"));
            let mind = |role, model: String, charter: &str, max_tokens| mind::Mind {
                role,
                model,
                charter: charter.to_string(),
                dir: minds.clone(),
                replay,
                max_tokens,
                api_base: api_base.clone(),
                key_env: api_key_env.clone(),
            };
            if charters.is_some() && harness.is_some() {
                anyhow::bail!("--charters already holds the harness the run wore; drop --harness");
            }
            let charter = |role: &str, built_in: &str, persona: &str| -> anyhow::Result<String> {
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
            let (gen_charter, critic_charter) = (
                charter(
                    "generator",
                    pipeline::GENERATOR,
                    pipeline::GENERATOR_HARNESS,
                )?,
                charter("critic", pipeline::CRITIC, pipeline::CRITIC_HARNESS)?,
            );
            let t = Duration::from_secs(timeout);
            let sandbox: Box<dyn sandbox::Sandbox> = match sandbox.as_str() {
                "docker" => Box::new(sandbox::Docker::build(dockerfile.as_deref(), t)?),
                "local" => Box::new(sandbox::Local { timeout: t }),
                s => anyhow::bail!("unknown sandbox {s}"),
            };
            let r = pipeline::run(pipeline::Config {
                src,
                out: out.clone(),
                generator: mind("generator", generator, &gen_charter, 16000),
                critic: mind("critic", critic, &critic_charter, 32000),
                sandbox,
                jobs,
                max_claims,
            })?;
            let md = std::fs::read_to_string(out.join("SPEC.md"))?;
            let shown: String = md
                .chars()
                .filter(|c| !c.is_control() || *c == '\n' || *c == '\t')
                .collect();
            println!("{shown}");
            eprintln!("trace head {}", r["head"].as_str().unwrap_or(""));
        }
        Cmd::Audit { run } => {
            println!("{}", serde_json::to_string_pretty(&pipeline::audit(&run)?)?)
        }
        Cmd::Fol { formula } => {
            let f = fol::parse(&formula).map_err(anyhow::Error::msg)?;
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
