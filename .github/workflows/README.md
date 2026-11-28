# GitHub Actions Workflows

Example workflows demonstrating Codex in CI/CD pipelines.

## Available Workflows

### `codex-review.yml`

Automated code review on pull requests using Codex.

**Features:**
- Triggers on PR open/update
- Reviews the diff for up to 20 changed code files
- Posts the final Codex response as a PR comment after a successful review
- Reports CLI errors in the job log
- Uses gpt-6-luna, the fast, low-cost model

**Setup:**

1. Add your OpenAI API key as a repository secret:
   - Go to Settings → Secrets → Actions
   - Add `OPENAI_API_KEY`

2. Enable workflow:
   - Copy `.github/workflows/codex-review.yml` to your repo
   - Adjust file patterns as needed

**Customization:**

```yaml
# Change which files trigger review
paths:
  - '**.java'
  - '**.py'
  # Add your extensions

# Use different model
--model <name-from-your-catalog>  # e.g. a more capable model for thorough reviews
--model gpt-6-luna   # Faster, cheaper
```

## Security Notes

- Never commit API keys to the repository
- Use GitHub Secrets for all credentials
- Prefer `--sandbox read-only` for review-only CI tasks (`codex exec` never prompts for approval)
- Review generated comments before merging
