# Cloudinary profile photos

Set `CLOUDINARY_CLOUD_NAME`, `CLOUDINARY_API_KEY` and `CLOUDINARY_API_SECRET` in the backend environment. Enable the Cloudinary moderation add-on used by the upload configuration in [cloudinary_config.py](../backend/app/cloudinary_config.py).

The authenticated upload endpoint accepts a photo up to 5 MB. It uploads with a temporary public ID and promotes the image under `matchmyroom/profiles/` after moderation. PostgreSQL stores the resulting secure URL on the user's profile. Photos are optional for using MatchMyRoom.
