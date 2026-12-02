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
    /// The run's own minds/: every call the run makes or reuses is archived here.
    pub archive: PathBuf,
    pub replay: bool,
    pub max_tokens: u64,
    /// Protocol the run follows; it fixes the request body and how a reply is read.
    pub protocol: u8,
    /// How long one HTTP request may take.
    pub timeout: std::time::Duration,
}

pub struct Reply {
    pub json: Value,
    pub request: String,
    /// The model and provider that actually answered, as the API reported them.
    pub model: String,
    pub provider: String,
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
        if self.protocol >= 2 {
            // Reasoning is returned beside the content, never inside it, so it need not be
            // excluded (not every provider honours `exclude`).
            return json!({
                "model": self.model,
                "max_tokens": self.max_tokens,
                "temperature": 0,
                "reasoning": {"effort": "low"},
                "messages": [{"role": "system", "content": self.charter}, {"role": "user", "content": user}],
            });
        }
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
        let archived = self.archive.join(format!("{request}.json"));
        let resp: Value = if path.is_file() {
            let bytes = std::fs::read(&path)?;
            let stored: Value = serde_json::from_slice(&bytes)
                .with_context(|| format!("{} is not a stored call", path.display()))?;
            if stored["request"] != body {
                bail!("{} is not the call for request {request}", path.display());
            }
            if archived != path {
                std::fs::create_dir_all(&self.archive)?;
                std::fs::write(&archived, &bytes)?;
            }
            stored["response"].clone()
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
            for attempt in 0..4u32 {
                if attempt > 0 {
                    std::thread::sleep(std::time::Duration::from_secs(2u64.pow(attempt)));
                }
                match ureq::post("https://openrouter.ai/api/v1/chat/completions")
                    .set("Authorization", &format!("Bearer {key}"))
                    .timeout(self.timeout)
                    .send_json(body.clone())
                {
                    Ok(r) => {
                        let v: Value = r.into_json()?;
                        if content(&v)
                            .and_then(|c| self.extract(c, list))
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
                    Err(ureq::Error::Status(c, _)) if c != 408 && c != 429 && c < 500 => {
                        bail!("{} ({}) failed: HTTP {c}", self.role, self.model)
                    }
                    Err(e) => last = e.to_string(),
                }
            }
            let v =
                got.with_context(|| format!("{} ({}) failed: {last}", self.role, self.model))?;
            let stored =
                serde_json::to_string_pretty(&json!({"request": body, "response": v}))? + "\n";
            for (d, p) in [(&self.dir, &path), (&self.archive, &archived)] {
                std::fs::create_dir_all(d)?;
                std::fs::write(p, &stored)?;
            }
            v
        };
        let text = content(&resp).context("reply has no content")?;
        let json = self
            .extract(text, list)
            .context("reply has no JSON object")?;
        if !json[list].is_array() {
            bail!("{} reply {request} has no \"{list}\" array", self.role);
        }
        Ok(Reply {
            json,
            request,
            model: resp["model"].as_str().unwrap_or("").to_string(),
            provider: resp["provider"].as_str().unwrap_or("").to_string(),
        })
    }

    fn extract(&self, text: &str, list: &str) -> Option<Value> {
        if self.protocol >= 2 {
            extract_object(text, list)
        } else {
            extract_json(text)
        }
    }
}

fn content(v: &Value) -> Option<&str> {
    v["choices"][0]["message"]["content"]
        .as_str()
        .filter(|s| !s.trim().is_empty())
}

/// Protocol 2: the first balanced top-level `{...}` in the reply that parses as JSON and has a
/// `list` array, so prose or code with braces around the object does not spoil it.
pub fn extract_object(s: &str, list: &str) -> Option<Value> {
    let b = s.as_bytes();
    let mut start = 0;
    while let Some(i) = s[start..].find('{') {
        let a = start + i;
        let (mut depth, mut in_str, mut esc) = (0usize, false, false);
        let mut end = None;
        for (j, &c) in b.iter().enumerate().skip(a) {
            if in_str {
                match c {
                    _ if esc => esc = false,
                    b'\\' => esc = true,
                    b'"' => in_str = false,
                    _ => {}
                }
                continue;
            }
            match c {
                b'"' => in_str = true,
                b'{' => depth += 1,
                b'}' => {
                    depth -= 1;
                    if depth == 0 {
                        end = Some(j);
                        break;
                    }
                }
                _ => {}
            }
        }
        // An unmatched `{` (e.g. in prose before the reply) is not the object; try the next one.
        let Some(e) = end else {
            start = a + 1;
            continue;
        };
        if let Ok(v) = serde_json::from_str::<Value>(&s[a..=e])
            && v[list].is_array()
        {
            return Some(v);
        }
        start = a + 1;
    }
    None
}

/// Protocol 1: the first `{` to the last `}` of the reply, parsed as JSON.
pub fn extract_json(s: &str) -> Option<Value> {
    let (a, b) = (s.find('{')?, s.rfind('}')?);
    if b < a {
        return None;
    }
    serde_json::from_str(&s[a..=b]).ok()
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn balanced_extraction() {
        let r = "Here: {\"claims\": [{\"id\": \"a}\"}]} and then `if x { y }`.";
        assert!(extract_json(r).is_none());
        assert_eq!(
            extract_object(r, "claims").unwrap()["claims"][0]["id"],
            "a}"
        );
        let r = "use {\"x\": 1} first\n```json\n{\"checks\": []}\n```";
        assert_eq!(extract_object(r, "checks").unwrap(), json!({"checks": []}));
        assert!(extract_object("{\"checks\": 1}", "checks").is_none());
        assert_eq!(
            extract_object("set { then {\"checks\": []}", "checks").unwrap(),
            json!({"checks": []})
        );
    }
}
