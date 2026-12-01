# Privacy

The plugin sends non-empty text values, their JSON paths and the target locale to `https://api.acedata.cloud/localization/translate` using a Dify-stored Ace Data Cloud application key. For text input it sends a single string value. For JSON input the plugin restores the translated strings into the original structure inside Dify. Ace Data Cloud processes the transmitted text to return a translation. Avoid putting secrets or other confidential content in your workflow inputs. [Ace Data Cloud privacy policy](https://platform.acedata.cloud/privacy)

Credential validation uses the read-only model catalog on the same host. Dify may retain input and output in workflow history. The plugin uses fixed HTTPS destinations and keeps credential and upstream response content out of its error messages.
