BASE_URL = "https://stellarburgers.education-services.ru"
REQUEST_TIMEOUT = 50

# Auth endpoints
REGISTER_ENDPOINT = "/api/auth/register"
LOGIN_ENDPOINT = "/api/auth/login"
USER_ENDPOINT = "/api/auth/user"

# Order endpoints
ORDERS_ENDPOINT = "/api/orders"

# Ingredients endpoint
INGREDIENTS_ENDPOINT = "/api/ingredients"

# HTTP status codes
STATUS_OK = 200
STATUS_BAD_REQUEST = 400
STATUS_UNAUTHORIZED = 401
STATUS_FORBIDDEN = 403
STATUS_INTERNAL_SERVER_ERROR = 500

# Response messages
MSG_USER_ALREADY_EXISTS = "User already exists"
MSG_REQUIRED_FIELDS = "Email, password and name are required fields"
MSG_INVALID_CREDENTIALS = "email or password are incorrect"
MSG_UNAUTHORIZED = "You should be authorised"
MSG_INGREDIENTS_REQUIRED = "Ingredient ids must be provided"

# Retry-параметры для логина после регистрации
LOGIN_RETRIES = 5
LOGIN_RETRY_DELAY = 5
