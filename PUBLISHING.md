# Publishing `delve-toolbox-sdk` to PyPI

This guide covers building and uploading the SDK package.

## 1) Prerequisites

- Python 3.9+
- A PyPI account: [https://pypi.org/account/register/](https://pypi.org/account/register/)
- (Recommended) A TestPyPI account: [https://test.pypi.org/account/register/](https://test.pypi.org/account/register/)

## 2) Create API tokens

- PyPI token: [https://pypi.org/manage/account/token/](https://pypi.org/manage/account/token/)
- TestPyPI token: [https://test.pypi.org/manage/account/token/](https://test.pypi.org/manage/account/token/)

## 3) Build distributions

From the `sdk` folder:

```bash
python -m pip install --upgrade pip build twine
python -m build
```

This creates:

- `dist/*.tar.gz`
- `dist/*.whl`

## 4) Check package metadata

```bash
python -m twine check dist/*
```

## 5) Upload to TestPyPI first

```bash
python -m twine upload --repository testpypi dist/*
```

When asked:

- Username: `__token__`
- Password: your TestPyPI token

Install test package:

```bash
pip install --index-url https://test.pypi.org/simple/ delve-toolbox-sdk
```

## 6) Upload to real PyPI

```bash
python -m twine upload dist/*
```

When asked:

- Username: `__token__`
- Password: your PyPI token

Install from PyPI:

```bash
pip install delve-toolbox-sdk
```

## 7) Versioning for next releases

For every new release, update version in:

- `pyproject.toml` (`[project].version`)
- `src/delve_toolbox_sdk/__init__.py` (`__version__`)

Then rebuild and upload again.

## Important

- You cannot upload the same version twice on PyPI.
- If upload fails because version exists, bump the version and rebuild.
- Update project URLs in `pyproject.toml` before publishing.
