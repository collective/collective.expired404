from DateTime import DateTime
from plone import api
from plone.app.layout.viewlets.common import ViewletBase
from zope.publisher.interfaces import NotFound


class ExpiredViewlet(ViewletBase):
    """viewlet that will raise a 404 Not Found error
    when the context item is not effective, which means that
    the effective date is in the future or the expiration date
    is in the past
    """

    def index(self):
        if (not api.user.has_permission("Modify portal content")) and (
            not self.context.isEffective(DateTime())
        ):
            return NotFound(self, self.context)

        return ""
