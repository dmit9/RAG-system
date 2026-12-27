# Delivery of Webhook Events

When a task is created or modified, the service sends a webhook to the subscriber's URL. The handler must return an HTTP 2xx response within five seconds. If the request fails or times out, the service will make up to three retry attempts. Use the `event_id` to prevent the same event from being processed more than once.