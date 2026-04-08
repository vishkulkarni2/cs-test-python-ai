# CodeSheriff Test - AI-Generated Python App

Vibecoded Flask app with bugs typical of AI code generation tools like Copilot, Cursor, ChatGPT.

## Bugs included
- Hallucinated API call (Flask request.get_user_id does not exist)
- SQL injection
- Insecure deserialization (pickle)
- MD5 password hashing
- Race condition (TOCTOU)
- Missing return statements (logic bugs)
- Mutable default arguments
- Path traversal
- Off-by-one error
- Debug mode in production
- Hardcoded API keys
