from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from tools.client import LocalizationClient, LocalizationError


class AceLocalizationProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict) -> None:
        try:
            LocalizationClient(credentials.get("acedata_bearer_token")).validate()
        except (TypeError, ValueError, LocalizationError) as error:
            raise ToolProviderCredentialValidationError(str(error)) from None
