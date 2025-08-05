# reviewers/ai_reviewer.py
import subprocess

def review_code_diff(filename, patch):
    prompt = f"""You are a code review assistant. Review the following code diff for security issues, bad practices, and give suggestions.

Filename: {filename}

Diff:
{patch}

Respond with your review:"""

    try:
        result = subprocess.run(
            ["ollama", "run", "codellama"],
            input=prompt.encode("utf-8"),
            capture_output=True,
            
        )
        output = result.stdout.decode("utf-8").strip()
        return output
    except subprocess.TimeoutExpired:
        return "Review failed: timeout."
    except Exception as e:
        return f"Review failed: {str(e)}"
