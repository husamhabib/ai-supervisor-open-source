# Publishing plan

1. Verify all source files in this starter are intended to be public.
2. Have the copyright owner approve a real open-source license. If MIT is approved, replace `LICENSE-PROPOSED-MIT.txt` with a file named `LICENSE` and remove the proposal caveat in README.
3. Create a **new empty public repository** in GitHub named `ai-supervisor-open-source`; do not initialize the repo with another README.
4. From the extracted folder (not from the private repository), run:

   git init -b main
   git add .
   git commit -m "Initial safe offline supervisor starter"
   git remote add origin https://github.com/husamhabib/ai-supervisor-open-source.git
   git push -u origin main

5. Confirm that the newly created repository contains only the intended starter files, and that its commit history does not include the private source repository.
6. Run GitHub Actions and check that tests pass. Do not present this starter as the full agentic system when applying for an open-source program.

**Do not clone, mirror, fork, or push the private repository's full history into a public repo.**
