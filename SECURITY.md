# Reporting a security issue

For a sensitive issue, use **Security → Report a vulnerability** on the GitHub repository if private reporting is available. If that option is unavailable, open an issue asking the maintainer for a private reporting channel. Omit technical details until a private channel is available.

Include the Visuals version, affected file, agent and operating system. Share a minimal reproduction with dummy inputs. Never post access tokens, unpublished designs, personal data or full machine paths in a public issue.

## Local tools and privacy

Visuals includes a Python helper that checks for known local files and reports their paths. The helper does not install software, launch the companion tools or contact external services. Its output can include your username.

Companion tools and agent clients have their own permissions and data handling. Review them before use. Run project code only in a trusted environment. Use sample data when demonstrating an issue.
