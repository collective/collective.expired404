from pytest_plone import fixtures_factory
from collective.expired404.testing import ACCEPTANCE_TESTING
from collective.expired404.testing import FUNCTIONAL_TESTING
from collective.expired404.testing import INTEGRATION_TESTING


pytest_plugins = ["pytest_plone"]


globals().update(
    fixtures_factory(
        (
            (ACCEPTANCE_TESTING, "acceptance"),
            (FUNCTIONAL_TESTING, "functional"),
            (INTEGRATION_TESTING, "integration"),
        )
    )
)
