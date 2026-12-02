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
            };
            let t = Duration::from_secs(timeout);
            let sandbox: Box<dyn sandbox::Sandbox> = match sandbox.as_str() {
                "docker" => Box::new(sandbox::Docker::build(dockerfile.as_deref(), t)?),
                "local" => Box::new(sandbox::Local { timeout: t }),
                s => anyhow::bail!("unknown sandbox {s}"),
            };
            let r = pipeline::run(pipeline::Config {
                src,
                out: out.clone(),
                generator: mind("generator", generator, pipeline::GENERATOR, 16000),
                critic: mind("critic", critic, pipeline::CRITIC, 32000),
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
