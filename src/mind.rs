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
    /// The run's own minds/: every call the run makes or reuses is archived here.
    pub archive: PathBuf,
    pub replay: bool,
    pub max_tokens: u64,
    /// Protocol the run follows; it fixes the request body and how a reply is read.
    pub protocol: u8,
    /// How long one HTTP request may take.
    pub timeout: std::time::Duration,
    /// Base URL of an OpenAI-compatible chat completions API.
    pub api_base: String,
    /// Environment variable holding the API key; an unset variable sends no key (local servers).
    pub key_env: String,
}

pub struct Reply {
    pub json: Value,
    pub request: String,
    /// The model and provider that actually answered, as the API reported them.
    pub model: String,
    pub provider: String,
    /// BLAKE3 of the stored call's bytes (`minds/<request>.json`), which protocol 3 pins.
    pub stored: String,
}

impl Mind {
    fn openrouter(&self) -> bool {
        self.api_base.trim_end_matches('/') == OPENROUTER
    }

    /// The endpoint, when it is not OpenRouter.
    pub fn endpoint(&self) -> Option<&str> {
        (!self.openrouter()).then_some(self.api_base.as_str())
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
            // Protocol 2: reasoning is returned beside the content, never inside it, so it need
            // not be excluded (not every provider honours `exclude`).
            b["reasoning"] = if self.protocol >= 2 {
                json!({"effort": "low"})
            } else {
                json!({"effort": "low", "exclude": true})
            };
        }
        b
    }

    /// One request; an HTTP error keeps its status so the caller can tell retryable ones apart.
    fn post(&self, body: &Value) -> Result<Value, (Option<u16>, String)> {
        let url = format!("{}/chat/completions", self.api_base.trim_end_matches('/'));
        let mut req = ureq::post(&url).timeout(self.timeout);
        if let Ok(key) = std::env::var(&self.key_env) {
            req = req.set("Authorization", &format!("Bearer {key}"));
        } else if self.openrouter() {
            return Err((
                None,
                format!("{} (an inference key) is not set", self.key_env),
            ));
        }
        match req.send_json(body.clone()) {
            Ok(r) => r.into_json().map_err(|e| (None, e.to_string())),
            Err(ureq::Error::Status(c, r)) => {
                Err((Some(c), format!("HTTP {c}: {}", r.status_text())))
            }
            Err(e) => Err((None, e.to_string())),
        }
    }

    /// Asks for a JSON object whose `list` field is an array. A reply without one is answered once
    /// with a repair turn (the stored record keeps both turns under the original request hash);
    /// otherwise the call is retried, then rejected.
    pub fn ask(&self, user: &str, list: &str) -> Result<Reply> {
        let body = self.body(user);
        let request = sha256_hex(serde_json::to_string(&body)?.as_bytes());
        let path = self.dir.join(format!("{request}.json"));
        let archived = self.archive.join(format!("{request}.json"));
        let usable = |v: &Value| {
            content(v)
                .and_then(|c| self.extract(c, list))
                .is_some_and(|j| j[list].is_array())
        };
        let (resp, stored_bytes): (Value, Vec<u8>) = if path.is_file() {
            let bytes = std::fs::read(&path)?;
            let stored: Value = serde_json::from_slice(&bytes)
                .with_context(|| format!("{} is not a stored call", path.display()))?;
            if stored["request"] != body {
                bail!("{} is not the call for request {request}", path.display());
            }
            // The body doesn't name the endpoint; the record does. Older records don't, and replay
            // takes them as they are.
            let from = stored["api_base"].as_str();
            if (from.is_some() || !self.replay) && from != self.endpoint() {
                bail!(
                    "{} was answered by another endpoint; use a separate --minds cache",
                    path.display()
                );
            }
            if archived != path {
                std::fs::create_dir_all(&self.archive)?;
                std::fs::write(&archived, &bytes)?;
            }
            (stored["response"].clone(), bytes)
        } else if self.replay {
            bail!(
                "replay: no stored response for {} request {request}",
                self.role
            );
        } else {
            let mut last = String::new();
            let mut got = None;
            for attempt in 0..4u32 {
                if attempt > 0 {
                    std::thread::sleep(std::time::Duration::from_secs(2u64.pow(attempt)));
                }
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
                    Err((Some(c), e)) if c != 408 && c != 429 && c < 500 => {
                        bail!("{} ({}) failed: {e}", self.role, self.model)
                    }
                    Err((_, e)) => last = e,
                }
            }
            let (v, repair) =
                got.with_context(|| format!("{} ({}) failed: {last}", self.role, self.model))?;
            let mut rec = json!({"request": body, "response": v});
            if let Some(e) = self.endpoint() {
                rec["api_base"] = json!(e);
            }
            if let Some(fix) = repair {
                rec["repair"] = fix;
            }
            let stored = serde_json::to_string_pretty(&rec)? + "\n";
            // Another run's minds/ must keep exactly the calls its trace makes.
            let bundle = self
                .dir
                .parent()
                .is_some_and(|p| p.join("trace.txt").is_file());
            for (d, p) in [(&self.dir, &path), (&self.archive, &archived)] {
                if d == &self.dir && bundle && self.dir != self.archive {
                    continue;
                }
                std::fs::create_dir_all(d)?;
                std::fs::write(p, &stored)?;
            }
            (v, stored.into_bytes())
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
            stored: crate::git1::hex(&crate::git1::b3(&stored_bytes)),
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

/// Protocol 1: the first `{` to the last `}` of the reply, parsed as JSON; failing that, the first
/// balanced `{...}` span that parses as a JSON object (prose or a second object around the answer).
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
    fn balanced_extraction() {
        let r = "Here: {\"claims\": [{\"id\": \"a}\"}]} and then `if x { y }`.";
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
        let m = |base: &str, protocol: u8| Mind {
            role: "critic",
            model: "m".into(),
            charter: "c".into(),
            dir: PathBuf::new(),
            archive: PathBuf::new(),
            replay: true,
            max_tokens: 1,
            protocol,
            timeout: std::time::Duration::from_secs(1),
            api_base: base.into(),
            key_env: "K".into(),
        };
        let or = m(OPENROUTER, 1);
        assert_eq!(or.id(), sha256_hex(b"critic\nm\n1\nc"));
        assert_eq!(or.body("u")["reasoning"]["exclude"], true);
        assert!(
            m(OPENROUTER, 2).body("u")["reasoning"]
                .get("exclude")
                .is_none()
        );
        let local = m("http://localhost:8000/v1", 2);
        assert_ne!(local.id(), or.id());
        assert!(local.body("u").get("reasoning").is_none());
        let d = std::env::temp_dir().join(format!("janeway-mind-{}", std::process::id()));
        std::fs::create_dir_all(&d).unwrap();
        let mut other = m("http://localhost:9000/v1", 2);
        other.dir = d.clone();
        other.archive = d.clone();
        let body = other.body("u");
        let name = sha256_hex(serde_json::to_string(&body).unwrap().as_bytes());
        let reply = json!({"choices": [{"message": {"content": "{\"list\": []}"}}]});
        let rec =
            json!({"request": body, "response": reply, "api_base": "http://localhost:8000/v1"});
        std::fs::write(d.join(format!("{name}.json")), rec.to_string()).unwrap();
        let err = other.ask("u", "list").err().unwrap().to_string();
        assert!(err.contains("another endpoint"), "{err}");
        std::fs::remove_dir_all(&d).ok();
    }
}
