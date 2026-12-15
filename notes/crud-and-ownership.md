# CRUD and ownership: my notes

1. Every route goes through the repository, and the ownership filter lives there, so it is applied to every route. The filter checks that the logged-in user's id matches the `owner_id` of the document.

2. If a document doesn't belong to someone, they shouldn't be aware it exists. Only the owner can see it, so we return 404 not found instead of 403.

3. A `null` title is bad input, so it should be caught at the schema level. The client then gets a 422 (your input was wrong). If the database catches it, the client gets a 500, which is wrong and hard to trace back.

4. Without the `@` decorator, the function is never attached, so Pydantic never knows `reject_null` exists and the validation is skipped.