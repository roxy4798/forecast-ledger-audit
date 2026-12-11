# Running the skills in agent environments

Each checkout contains one directory-level Agent Skill with an executable Python CLI. Keep the checkout under its declared skill name, including its scripts and supporting files. The input path passed to the program is relative to the shell working directory unless absolute. From another working directory, pass the full paths to both the script and its input.

| Environment | How to use the checkout | Evidence level |
| --- | --- | --- |
| Standalone Python | Run the quick start from the checkout with Python 3.11 or later. | Actual execution results and interpreter versions are recorded in each repository's evaluation. |
| Codex CLI, IDE or desktop | Place the checkout under the project's `.agents/skills/`. Invoke the skill by name and permit Python execution in the workspace. | Documented interface. Host discovery requires a separate integration test. [Codex skill loading](https://learn.chatgpt.com/docs/build-skills) |
| Claude Code | Place the checkout under the project's `.claude/skills/` and use `/<skill-name>` in the trusted project. | Documented interface. Host discovery requires a separate integration test. [Claude Code skills](https://code.claude.com/docs/en/skills) |
| Gemini CLI | Place the checkout under `.gemini/skills/` or its workspace alias `.agents/skills/`. | Documented interface. Host execution untested. [Gemini CLI discovery](https://geminicli.com/docs/cli/skills/) |
| Cursor | Use an edition with Agent Skills support and make the checkout available through its skill discovery mechanism. | Editor and CLI support documented as of Cursor 2.4. Host execution untested. [Cursor 2.4 release notes](https://prod.cursor.com/changelog/2-4) |
| ChatGPT agent environments | Desktop supports standalone skills. Chat and Work also support distribution through plugins. The environment must expose the reviewed files and a Python runtime to execute the CLI. | Documented packaging options. No hosted plugin package or hosted execution test supplied. [ChatGPT skill authoring](https://learn.chatgpt.com/docs/build-skills) |
| Local agent, custom framework or multi-agent orchestrator | Expose the skill description for discovery, load its body when selected, call the CLI with an argument vector and parse stdout as JSON on success. Give each invocation its own input file or immutable copy. | Proposed adapter contract. Each integration must test discovery, path mapping, process status and output parsing. [Client implementation guide](https://agentskills.io/client-implementation/adding-skills-support) |

To verify a host, start a clean project, install one reviewed checkout, invoke the skill by name against a bundled example, and compare the JSON to a direct CLI invocation using the same input. Repeat with invalid input and confirm that the host reports the failure. Record the host version, OS, Python version, command and observed result before labeling that integration tested.

Codex CLI 0.174.0-alpha.17 on Windows discovered this checkout as an enabled project skill through `skills/list` in an isolated trusted project. Automatic model selection and end-to-end conversations remain untested.
