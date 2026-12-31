# AI Agent Development Guidelines

## Project Context

Safe Workspace Recovery Agent is an artificial intelligence project designed to identify rebuildable files and recommend reversible recovery actions within a controlled workspace.

## Project Structure

- SafeRecovery.ipynb contains the main implementation.
- README.md provides project information and execution instructions.
- Project documentation describes technical decisions and system behavior.

## Coding Guidelines

- Use Python for implementation.
- Use descriptive variable and function names.
- Keep functions simple and understandable.
- Add comments where necessary.
- Maintain readable and organized code.

## Development Constraints

- Operate only within the synthetic test workspace.
- Never permanently delete files.
- Require explicit approval before quarantine operations.
- Protect important and unknown files.
- Verify file integrity before restoration.
- Prevent overwriting existing files.

## Testing Guidelines

- Run all notebook cells after making changes.
- Verify file classification results.
- Test quarantine and restoration functionality.
- Compare agent performance with the baseline.
- Confirm that unsafe operations are blocked.

## AI Assistance Guidelines

- Review AI-generated code before accepting changes.
- Validate suggested solutions through testing.
- Document AI assistance in AI_USAGE.md.
- Maintain meaningful development history.
