# Ace Localization for Dify

> **Retired standalone Dify plugin.** Standalone Dify development and new submissions have ended. Existing installations can continue using the original plugin. The last author package is [v0.1.1](https://github.com/AceDataCloud/LocalizationDify/releases/tag/v0.1.1) and remains available for workspaces that allow local installation. For new workflows, use the documented Localization API where the workspace supports HTTP requests. Preserve placeholders and match the existing output shape before switching.

Translate text or a nested JSON locale file in a Dify Workflow. The JSON mode returns a JSON string containing the original object and array structure, keys, numbers, booleans and nulls. The tool checks supported placeholders before it returns translated text.

## Setup

1. Install Ace Localization in a Dify workspace. For a local `.difypkg`, use your workspace's authorized local package settings.
2. In **Tools → Ace Localization**, authorize a General application key that can use Localization and the read-only model catalog. Dify checks the key through the model catalog. [Ace Data Cloud applications](https://platform.acedata.cloud/console/applications?utm_source=dify&utm_medium=referral&utm_campaign=evergreen) On the **General Application** card, if no key is shown, select **Create API Key**, then copy the key shown. For a separate key, use **Manage Keys → Create**.
3. Import the [text example](https://github.com/AceDataCloud/LocalizationDify/blob/main/examples/localize-text.dify.yml) or [nested JSON example](https://github.com/AceDataCloud/LocalizationDify/blob/main/examples/localize-json.dify.yml). Choose the target locale and the input format in the Localize node. You can also add the tool to an existing Workflow and bind `localized_content` and `locale` to downstream nodes.
4. Run the workflow once. This sends one request to the Beta Localization API using your application key. Review usage and pricing in your Ace Data Cloud console. [Localization request guide](https://platform.acedata.cloud/documents/localization/translate)

## Inputs and outputs

- **Text** accepts a non-empty string such as `Welcome, {name}. Your count is %d.` The `localized_content` output is translated text.
- **JSON** accepts a JSON object or array, such as `{"greeting":"Welcome, ${name}","items":[{"message":"Total: %1$d"},42,true,null]}`. The tool sends only non-empty string leaves and their paths to the service, then restores the structure locally. Empty strings and non-string values remain in place. The `localized_content` output is the resulting JSON as a string.
- The first version uses `gpt-3.5` and accepts 4,096 UTF-8 bytes of input. Each encoded path and text value can use up to 1,024 UTF-8 bytes. Supported placeholders include `{name}`, `${name}`, `%{name}`, `{{name}}`, `%s`, `%1$d`, `%(name)s` and `%%`. The tool rejects missing or changed paths, locale or supported placeholders. Sequential placeholders keep their original order.

Use content you are authorized to send to Ace Data Cloud. If a timeout makes a request uncertain, check the original request history before running the node again. [Privacy](PRIVACY.md) · [Plugin source](https://github.com/AceDataCloud/LocalizationDify)
