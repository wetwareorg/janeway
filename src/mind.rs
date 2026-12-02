//! Minds: chat models behind any OpenAI-compatible endpoint (OpenRouter by default), with every
//! request and response stored by the sha256 of the request, so a run can be replayed offline and
//! its model calls audited.

use crate::trace::sha256_hex;
use anyhow::{Context, Result, bail};
use serde_json::{Value, json};
use std::path::PathBuf;

pub const OPENROUTER: &str = "https://openrouter.ai/api/v1";

pub struct Mind {
    pub role: &'static str,
    pub model: String,
    pub charter: String,
    pub dir: PathBuf,
    pub replay: bool,
    pub max_tokens: u64,
    /// Base URL of an OpenAI-compatible chat completions API.
    pub api_base: String,
    /// Environment variable holding the API key; an unset variable sends no key (local servers).
    pub key_env: String,
}

pub struct Reply {
    pub json: Value,
    pub request: String,
}

impl Mind {
    fn openrouter(&self) -> bool {
        self.api_base.trim_end_matches('/') == OPENROUTER
    }

    /// Pin of the stored program: sha256 of role, model, charter and parameters (and the endpoint,
    /// when it is not OpenRouter).
    pub fn id(&self) -> String {
        let mut s = format!(
            "{}\n{}\n{}\n{}",
            self.role, self.model, self.max_tokens, self.charter
        );
        if !self.openrouter() {
            s = format!("{}\n{s}", self.api_base);
        }
        sha256_hex(s.as_bytes())
    }

    fn body(&self, user: &str) -> Value {
        let mut b = json!({
            "model": self.model,
            "max_tokens": self.max_tokens,
            "temperature": 0,
            "messages": [{"role": "system", "content": self.charter}, {"role": "user", "content": user}],
        });
        if self.openrouter() {
            b["reasoning"] = json!({"effort": "low", "exclude": true});
        }
        b
    }

    fn post(&self, body: &Value) -> Result<Value, String> {
        let url = format!("{}/chat/completions", self.api_base.trim_end_matches('/'));
        let mut req = ureq::post(&url).timeout(std::time::Duration::from_secs(900));
        if let Ok(key) = std::env::var(&self.key_env) {
            req = req.set("Authorization", &format!("Bearer {key}"));
        } else if self.openrouter() {
            return Err(format!("{} (an inference key) is not set", self.key_env));
        }
        match req.send_json(body.clone()) {
            Ok(r) => r.into_json().map_err(|e| e.to_string()),
            Err(e) => Err(e.to_string()),
        }
    }

    /// Asks for a JSON object whose `list` field is an array. A reply without one is answered once
    /// with a repair turn (the stored record keeps both turns under the original request hash);
    /// otherwise the call is retried, then rejected.
    pub fn ask(&self, user: &str, list: &str) -> Result<Reply> {
        let body = self.body(user);
        let request = sha256_hex(serde_json::to_string(&body)?.as_bytes());
        let path = self.dir.join(format!("{request}.json"));
        let usable = |v: &Value| {
            content(v)
                .and_then(extract_json)
                .is_some_and(|j| j[list].is_array())
        };
        let resp: Value = if path.exists() {
            serde_json::from_str::<Value>(&std::fs::read_to_string(&path)?)?["response"].clone()
        } else if self.replay {
            bail!(
                "replay: no stored response for {} request {request}",
                self.role
            );
        } else {
            let mut last = String::new();
            let mut got = None;
            for _ in 0..3 {
                match self.post(&body) {
                    Ok(v) if usable(&v) => {
                        got = Some((v, None));
                        break;
                    }
                    Ok(v) => {
                        last = format!(
                            "unusable reply: {}",
                            serde_json::to_string(&v)?
                                .chars()
                                .take(400)
                                .collect::<String>()
                        );
                        let Some(said) = content(&v) else { continue };
                        let mut fix = body.clone();
                        let msgs = fix["messages"].as_array_mut().unwrap();
                        msgs.push(json!({"role": "assistant", "content": said}));
                        msgs.push(json!({"role": "user", "content": format!(
                            "That reply is not one JSON object with a \"{list}\" array. Reply again with only that JSON object, no prose and no code fence."
                        )}));
                        if let Ok(w) = self.post(&fix)
                            && usable(&w)
                        {
                            got = Some((w, Some(fix)));
                            break;
                        }
                    }
                    Err(e) => last = e,
                }
            }
            let (v, repair) =
                got.with_context(|| format!("{} ({}) failed: {last}", self.role, self.model))?;
            let mut rec = json!({"request": body, "response": v});
            if let Some(fix) = repair {
                rec["repair"] = fix;
            }
            std::fs::create_dir_all(&self.dir)?;
            std::fs::write(&path, serde_json::to_string_pretty(&rec)? + "\n")?;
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

/// The first `{` to the last `}` of the reply, parsed as JSON; failing that, the first balanced
/// `{...}` span that parses as a JSON object (prose or a second object around the answer).
pub fn extract_json(s: &str) -> Option<Value> {
    let (a, b) = (s.find('{')?, s.rfind('}')?);
    if b < a {
        return None;
    }
    if let Ok(v) = serde_json::from_str(&s[a..=b]) {
        return Some(v);
    }
    for (i, _) in s.match_indices('{') {
        let mut de = serde_json::Deserializer::from_str(&s[i..]).into_iter::<Value>();
        if let Some(Ok(v @ Value::Object(_))) = de.next() {
            return Some(v);
        }
    }
    None
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn extracts_the_answer_around_prose() {
        assert_eq!(extract_json("x {\"a\": [1]} y").unwrap()["a"][0], 1);
        let fenced = "Note {not json}.\n```json\n{\"claims\": []}\n```\nDone {.}";
        assert!(extract_json(fenced).unwrap()["claims"].is_array());
        let two = "{\"claims\": [1]}\n{\"claims\": [2]}";
        assert_eq!(extract_json(two).unwrap()["claims"][0], 1);
        assert!(extract_json("no object").is_none());
    }

    #[test]
    fn openrouter_bodies_and_pins_are_unchanged() {
        let m = |base: &str| Mind {
            role: "critic",
            model: "m".into(),
            charter: "c".into(),
            dir: PathBuf::new(),
            replay: true,
            max_tokens: 1,
            api_base: base.into(),
            key_env: "K".into(),
        };
        let or = m(OPENROUTER);
        assert_eq!(or.id(), sha256_hex(b"critic\nm\n1\nc"));
        assert!(or.body("u").get("reasoning").is_some());
        let local = m("http://localhost:8000/v1");
        assert_ne!(local.id(), or.id());
        assert!(local.body("u").get("reasoning").is_none());
    }
}
