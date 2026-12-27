# SaaS Service Documentation (Demo)

## Account Management

Users can change their name and interface language in the "Account Settings" section. Changes take effect once the "Save" button is clicked. To change your email address, go to the "Security" tab and verify the new address via the link sent to your inbox. If you do not receive the email, please check your "Spam" folder. If you lose access to your account, please contact support.

Two-factor authentication (2FA) can be enabled using an authenticator app. Once set up, be sure to store your backup codes in a secure location. Each backup code can be used only once. If you lose your device, you can regain access to your account using one of these saved codes.

## Project Management

Project owners can invite members via email and assign them specific roles. An "Administrator" manages project settings, an "Editor" creates and modifies tasks, and an "Observer" has read-only access. Role changes take effect immediately upon saving. Removing a member does not delete the tasks they have created.

Archiving a project hides it from the list of active projects, though all tasks and comments are preserved. Project owners can restore an archived project by navigating to the list of archived projects and selecting the "Restore" option.

## Notification Settings

Notifications for new comments and changes to task statuses can be configured individually. To do this, open your project settings and go to the "Notifications" tab. Users can choose to receive notifications via email or within the application. These settings apply only to the individual user.

"Quiet Mode" allows you to temporarily disable notifications. Simply specify the start and end times for this period, based on your local time zone. Please note that critical security-related notifications will still be delivered, even when Quiet Mode is enabled. ## Webhook Event Delivery

To set up webhooks, go to "Project Settings" → "Integrations" → "Webhooks." Click "Add Subscription," provide the HTTPS URL of your handler, and select the event types. Once saved, you can send a test event by clicking "Test Connection."

When a task is created or modified, the service sends a webhook to the subscriber's URL. The handler must return an HTTP 2xx response within five seconds. If the request fails or times out, the service will make up to three retry attempts. Use the `event_id` to prevent the same event from being processed more than once.

## Data Export

The project owner can download all tasks in CSV or JSON format. To do this, go to "Project Settings" → "Export" and select the desired format. Once the file is ready, a download link will appear in your notifications. Users without the "owner" role cannot initiate an export.

## Working with the API

API keys are created in the integration settings. Store your key securely on your server; do not expose it in client-side JavaScript. If a key is compromised, revoke it and generate a new one. The API allows up to 60 requests per minute per key. Exceeding this limit will result in an HTTP 429 response. Before retrying, check the `Retry-After` header for guidance.

## Contacting Support

When submitting a support request, please include the project name, a description of the issue, and the steps to reproduce it. Do not include passwords, API keys, or backup codes. You can view your request history in the "Support" section. Responses from support agents will appear within the specific support ticket.