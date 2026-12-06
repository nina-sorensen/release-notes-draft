# Order portal (branch demo)

Pennywhistle Print Works — customer order portal.

Small web app that handles our online print orders: product pricing,
stock choices and bulk discounts.

## Test suite

    pip install --user pytest
    python -m pytest -v

The pricing rules live in `portal.py` and are covered by `test_portal.py`.

## CI

Builds run on CircleCI (see `.circleci/config.yml`): the `test` job runs the
full pytest suite on every push and pull request.
