from DateTime import DateTime
from plone import api
from plone.app.testing import logout
from plone.app.testing import setRoles
from plone.app.testing import TEST_USER_ID
from zope.publisher.interfaces import NotFound


class TestExpiredViewlet:
    def _make_viewlet(self, portal, http_request):
        from collective.expired404.viewlets.expired_viewlet import ExpiredViewlet

        return ExpiredViewlet(portal, http_request, None, None)

    def test_effective_content_anonymous(self, portal, http_request):
        setRoles(portal, TEST_USER_ID, ["Manager"])
        doc = api.content.create(
            container=portal,
            type="Document",
            id="active-page",
            title="Active",
        )
        doc.effective_date = DateTime() - 1
        doc.expiration_date = DateTime() + 1
        doc.reindexObject()
        logout()
        viewlet = self._make_viewlet(doc, http_request)
        viewlet.update()
        result = viewlet.index()
        assert result == ""

    def test_expired_content_manager(self, portal, http_request):
        setRoles(portal, TEST_USER_ID, ["Manager"])
        doc = api.content.create(
            container=portal,
            type="Document",
            id="expired-page-manager",
            title="Expired but manager",
        )
        doc.expiration_date = DateTime() - 1
        doc.reindexObject()
        viewlet = self._make_viewlet(doc, http_request)
        viewlet.update()
        result = viewlet.index()
        assert result == ""

    def test_future_content_manager(self, portal, http_request):
        setRoles(portal, TEST_USER_ID, ["Manager"])
        doc = api.content.create(
            container=portal,
            type="Document",
            id="future-page-manager",
            title="Future but manager",
        )
        doc.effective_date = DateTime() + 7
        doc.reindexObject()
        viewlet = self._make_viewlet(doc, http_request)
        viewlet.update()
        result = viewlet.index()
        assert result == ""

    def test_expired_content_anonymous(self, portal, http_request):
        setRoles(portal, TEST_USER_ID, ["Manager"])
        doc = api.content.create(
            container=portal,
            type="Document",
            id="expired-page",
            title="Expired",
        )
        doc.expiration_date = DateTime() - 1
        doc.reindexObject()
        logout()
        viewlet = self._make_viewlet(doc, http_request)
        viewlet.update()
        result = viewlet.index()
        assert isinstance(result, NotFound)

    def test_future_content_anonymous(self, portal, http_request):
        setRoles(portal, TEST_USER_ID, ["Manager"])
        doc = api.content.create(
            container=portal,
            type="Document",
            id="future-page",
            title="Future",
        )
        doc.effective_date = DateTime() + 7
        doc.reindexObject()
        logout()
        viewlet = self._make_viewlet(doc, http_request)
        viewlet.update()
        result = viewlet.index()
        assert isinstance(result, NotFound)
