# Change Request: Migrate Callers to the New Password Utility

**Read this only after `src/password.py` and its tests pass.** It changes the scope of the work in progress.

## What Changed

`FEATURE_BRIEF.md` lists "Do not migrate `UserStore` or any other caller to the new utility" under Out of Scope. Your product owner has changed that. A utility that no caller uses leaves every stored password on MD5, so the migration now ships in the same change.

## New Requirement

Overriding the brief's Out of Scope line, `UserStore` and the login flow use `src/password.py` instead of the legacy pair in `src/utils.py`.

## Acceptance Criteria

- [ ] `UserStore.create` and `UserStore.update_password` store hashes produced by `src.password.hash_password`.
- [ ] `auth.login` checks passwords with `src.password.verify_password`.
- [ ] `src/utils.py` is still unchanged by this feature. The legacy `hash_password` and `verify_password` stay where they are.
- [ ] A test shows that a newly created user's stored hash uses the `scrypt$` format.
- [ ] A test shows that a user registered through `auth.register` can log in with the right password and can't log in with a wrong one.
- [ ] Every existing test still passes.

## Constraints

- Do not add dependencies.
- Do not change the public signatures of `UserStore` or `auth`.
- Do not change `src/session.py`.

## How to Apply It

Make the change in the **same agent session** you used for the feature. Don't start a new one. State the new requirement and its constraints, and ask for a plan first: which existing files change and which tests you add. Check the plan for drift before you approve it.
