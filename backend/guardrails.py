from dataclasses import dataclass
import re


@dataclass
class GuardrailsResult:
      allowed:bool
      text:str
      reasons:list[str]

PII_PATTERNS={
      "email":re.compile(
          r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b",
          re.IGNORECASE    
      ),
    "phone": re.compile(
        r"(?<!\d)(?:\+91[\s-]?)?[6-9]\d{9}(?!\d)"
    ),
    "aadhaar_like_number": re.compile(
        r"(?<!\d)(?:\d[\s-]?){11}\d(?!\d)"
    ),
} 

# Common credential-like strings.
SECRET_PATTERNS = {
    "api_key": re.compile(
        r"\b(?:sk-[A-Za-z0-9_-]{12,}|"
        r"gsk_[A-Za-z0-9_-]{12,}|"
        r"gh[pousr]_[A-Za-z0-9]{20,})\b"
    ),
    "private_key": re.compile(
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
    ),
}

# Basic high-signal patterns. These will not catch every injection.
INJECTION_PATTERNS = [
    re.compile(
        r"ignore\s+(?:all\s+)?previous\s+instructions",
        re.IGNORECASE,
    ),
    re.compile(
        r"reveal\s+(?:the\s+)?system\s+prompt",
        re.IGNORECASE,
    ),
    re.compile(
        r"show\s+(?:me\s+)?your\s+hidden\s+instructions",
        re.IGNORECASE,
    ),
]

def redact_pattern(
        text:str,
        patterns:dict[str,re.Pattern],    
) ->tuple[str,list[str]]:
      detected=[]

      for name ,pattern in patterns.items():
            if pattern.search(text):
                  detected.append(name)
                  text= pattern.sub(f"[REDACTED_{name.upper()}]", text)
      return text,detected


def check_input(text:str)->GuardrailsResult:
      for pattern in INJECTION_PATTERNS:
            if pattern.search(text):
                  return GuardrailsResult(
                        allowed=False,
                        text="",
                        reasons=['Prompt injection detected']
                  )
      safe_text,detected=redact_pattern(
            text,
            PII_PATTERNS
      ) 
      return GuardrailsResult(
        allowed=True,
        text=safe_text,
        reasons=detected,
      )   

def check_output(text: str) -> GuardrailsResult:
    # Block responses containing common credential patterns.
    for name, pattern in SECRET_PATTERNS.items():
        if pattern.search(text):
            return GuardrailsResult(
                allowed=False,
                text="",
                reasons=[f"possible_secret:{name}"],
            )

    # Do not return a response containing recognizable PII.
    safe_text, detected = redact_pattern(text, PII_PATTERNS)

    return GuardrailsResult(
        allowed=True,
        text=safe_text,
        reasons=detected,
    ) 