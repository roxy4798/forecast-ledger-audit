# Security policy for Forecast Ledger Audit

Historical forecasts and outcomes may disclose confidential events. Review event identifiers, timestamps and the entire report before sharing.

The runtime expects an explicitly selected local JSON file. The data and report stay in the invoking process and its standard streams. Review the host agent's own logging and tool permissions before using confidential inputs. Keep the input in a directory controlled by the caller. Uploaded reports or remote agent sessions have their own access controls.

For a suspected vulnerability, send a minimal synthetic input through the repository's private vulnerability reporting channel when enabled. If it is unavailable, open an issue asking for private contact without disclosing sensitive details. Include the revision, Python version and observed impact. During prerelease development, fixes target the current development branch.
