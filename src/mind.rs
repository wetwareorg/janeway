//! Minds: OpenRouter chat models, with every request and response stored by the sha256 of the
//! request, so a run can be replayed offline and its model calls audited.

use crate::trace::sha256_hex;
use anyhow::{Context, Result, bail};
use serde_json::{Value, json};
use std::path::PathBuf;

pub struct Mind {
    pub role: &'static str,
    pub model: String,
    pub charter: String,
    pub dir: PathBuf,
    pub replay: bool,
    pub max_tokens: u64,
}

pub struct Reply {
    pub json: Value,
    pub request: String,
}

impl Mind {
    /// Pin of the stored program: sha256 of role, model, charter and parameters.
    pub fn id(&self) -> String {
        sha256_hex(
            format!(
                "{}\n{}\n{}\n{}",
                self.role, self.model, self.max_tokens, self.charter
            )
            .as_bytes(),
        )
    }

    fn body(&self, user: &str) -> Value {
        json!({
            "model": self.model,
            "max_tokens": self.max_tokens,
            "temperature": 0,
            "reasoning": {"effort": "low", "exclude": true},
            "messages": [{"role": "system", "content": self.charter}, {"role": "user", "content": user}],
        })
    }

    /// Asks for a JSON object whose `list` field is an array; replies without one are retried, then rejected.
    pub fn ask(&self, user: &str, list: &str) -> Result<Reply> {
        let body = self.body(user);
        let request = sha256_hex(serde_json::to_string(&body)?.as_bytes());
        let path = self.dir.join(format!("{request}.json"));
        let resp: Value = if path.exists() {
            serde_json::from_str::<Value>(&std::fs::read_to_string(&path)?)?["response"].clone()
        } else if self.replay {
            bail!(
                "replay: no stored response for {} request {request}",
                self.role
            );
        } else {
            let key = std::env::var("OPENROUTER_KEY")
                .context("OPENROUTER_KEY (an inference key) is not set")?;
            let mut last = String::new();
            let mut got = None;
            for _ in 0..3 {
                match ureq::post("https://openrouter.ai/api/v1/chat/completions")
                    .set("Authorization", &format!("Bearer {key}"))
                    .timeout(std::time::Duration::from_secs(900))
                    .send_json(body.clone())
                {
                    Ok(r) => {
                        let v: Value = r.into_json()?;
                        if content(&v)
                            .and_then(extract_json)
                            .is_some_and(|j| j[list].is_array())
                        {
                            got = Some(v);
                            break;
                        }
                        last = format!(
                            "unusable reply: {}",
                            serde_json::to_string(&v)?
                                .chars()
                                .take(400)
                                .collect::<String>()
                        );
                    }
                    Err(e) => last = e.to_string(),
                }
            }
            let v =
                got.with_context(|| format!("{} ({}) failed: {last}", self.role, self.model))?;
            std::fs::create_dir_all(&self.dir)?;
            std::fs::write(
                &path,
                serde_json::to_string_pretty(&json!({"request": body, "response": v}))? + "\n",
            )?;
            v
        };
        let text = content(&resp).context("reply has no content")?;
        let json = extract_json(text).context("reply has no JSON object")?;
        if !json[list].is_array() {
            bail!("{} reply {request} has no \"{list}\" array", self.role);
        }
        Ok(Reply { json, request })
    }
}

fn content(v: &Value) -> Option<&str> {
    v["choices"][0]["message"]["content"]
        .as_str()
        .filter(|s| !s.trim().is_empty())
}

/// The first `{` to the last `}` of the reply, parsed as JSON.
pub fn extract_json(s: &str) -> Option<Value> {
    let (a, b) = (s.find('{')?, s.rfind('}')?);
    if b < a {
        return None;
    }
    serde_json::from_str(&s[a..=b]).ok()
}
