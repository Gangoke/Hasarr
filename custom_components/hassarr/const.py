DOMAIN = "hassarr"

# Service name
SERVICE_REQUEST_MEDIA = "request_media"

# Events
EVENT_REQUEST_COMPLETE = f"{DOMAIN}_request_complete"
EVENT_REQUEST_FAILED = f"{DOMAIN}_request_failed"

# Backend selection
CONF_BACKEND = "backend"  # "seerr" | "arr"

# Seerr config
CONF_BASE_URL = "base_url"
CONF_API_KEY = "api_key"

# Seerr extra defaults
CONF_SEERR_SERVER_ID = "seerr_server_id"              # int or None (legacy)
CONF_SEERR_SERVER_ID_RADARR = "seerr_radarr_server_id"  # int or None
CONF_SEERR_SERVER_ID_SONARR = "seerr_sonarr_server_id"  # int or None
CONF_SEERR_PROFILE_ID_MOVIE = "seerr_profile_id_movie"  # int or None
CONF_SEERR_PROFILE_ID_TV = "seerr_profile_id_tv"        # int or None
CONF_SEERR_USER_ID = "seerr_user_id"                    # int or None

# Service-call overrides for Seerr
CONF_SEERR_SERVER_ID_OVERRIDE = "seerr_server_id"
CONF_SEERR_PROFILE_ID_OVERRIDE = "seerr_profile_id"

# ARR defaults (used if backend == "arr")
CONF_RADARR_URL = "radarr_url"
CONF_RADARR_KEY = "radarr_api_key"
CONF_RADARR_ROOT = "radarr_root"
CONF_RADARR_PROFILE = "radarr_quality_profile_id"

CONF_SONARR_URL = "sonarr_url"
CONF_SONARR_KEY = "sonarr_api_key"
CONF_SONARR_ROOT = "sonarr_root"
CONF_SONARR_PROFILE = "sonarr_quality_profile_id"

# Options: multiple presets and default seasons
CONF_PRESETS = "presets"  # list[dict], see README for schema
CONF_DEFAULT_TV_SEASONS = "default_tv_seasons"  # "season1" | "all"
DEFAULT_TV_SEASONS_CHOICES = ["season1", "all"]

# Service-time overrides / selectors (ARR backend)
CONF_PROFILE_PRESET = "profile_preset"
CONF_QUALITY_PROFILE_ID = "quality_profile_id"      # movie or tv
CONF_ROOT_FOLDER_PATH = "root_folder_path"

# Runtime storage
STORAGE_CLIENT = "client"
STORAGE_BACKEND = "backend"
