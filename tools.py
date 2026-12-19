import re


DOCUMENTATION = {
    "400": {
        "title": "400 Bad Request",
        "meaning": "The server cannot process the request because the input is invalid.",
        "checks": [
            "Check the request body and JSON formatting.",
            "Verify that all required fields are included.",
            "Check query parameters and data types.",
            "Confirm that the Content-Type header is correct."
        ]
    },
    "401": {
        "title": "401 Unauthorized",
        "meaning": "Authentication credentials may be missing, invalid, or expired.",
        "checks": [
            "Check the Authorization header.",
            "Verify that the access token is valid and not expired.",
            "Check the authentication method required by the API."
        ]
    },
    "403": {
        "title": "403 Forbidden",
        "meaning": "The server understood the request but refuses to authorize it.",
        "checks": [
            "Check the permissions associated with your account.",
            "Verify the API key's access scope.",
            "Check the server's access-control policies."
        ]
    },
    "404": {
        "title": "404 Not Found",
        "meaning": "The requested endpoint or resource could not be found.",
        "checks": [
            "Verify the endpoint URL and API route.",
            "Check the resource ID.",
            "Confirm that the endpoint exists in the API documentation.",
            "Check whether the resource has been deleted."
        ]
    },
    "408": {
        "title": "408 Request Timeout",
        "meaning": "The server did not receive the complete request in time.",
        "checks": [
            "Check network stability.",
            "Review client and server timeout settings.",
            "Retry cautiously if the operation is safe to repeat."
        ]
    },
    "409": {
        "title": "409 Conflict",
        "meaning": "The request conflicts with the current state of the resource.",
        "checks": [
            "Check whether the record already exists.",
            "Verify the current resource state before updating it.",
            "Review version conflicts and duplicate submissions."
        ]
    },
    "422": {
        "title": "422 Unprocessable Entity",
        "meaning": "The server could not process the submitted data because of validation issues.",
        "checks": [
            "Check required fields and their values.",
            "Verify the expected data types and formats.",
            "Review the validation details returned by the API."
        ]
    },
    "429": {
        "title": "429 Too Many Requests",
        "meaning": "The client has sent too many requests within a given period.",
        "checks": [
            "Reduce the request frequency.",
            "Respect the Retry-After header when present.",
            "Use exponential backoff for retries.",
            "Check the API's rate-limit documentation."
        ]
    },
    "500": {
        "title": "500 Internal Server Error",
        "meaning": "The server encountered an unexpected condition.",
        "checks": [
            "Inspect server-side logs if you have access.",
            "Check the request payload for unexpected values.",
            "Verify whether the API provider reports an outage.",
            "Contact the API provider if the problem persists."
        ]
    },
    "502": {
        "title": "502 Bad Gateway",
        "meaning": "A gateway or proxy received an invalid response from an upstream server.",
        "checks": [
            "Check the upstream service's health.",
            "Verify the gateway and proxy configuration.",
            "Retry later if the issue appears temporary."
        ]
    },
    "503": {
        "title": "503 Service Unavailable",
        "meaning": "The server is temporarily unable to handle the request.",
        "checks": [
            "Check the service status page.",
            "Look for maintenance or overload notifications.",
            "Retry after a delay and respect Retry-After if provided."
        ]
    },
    "504": {
        "title": "504 Gateway Timeout",
        "meaning": "A gateway did not receive a timely response from an upstream server.",
        "checks": [
            "Check upstream service response times.",
            "Review gateway and client timeout settings.",
            "Inspect server logs if available.",
            "Avoid aggressive repeated requests."
        ]
    }
}


def retrieve_documentation(query: str) -> str:
    """
    Find troubleshooting guidance using HTTP status codes
    and common Python/API error names.
    """

    if not isinstance(query, str) or not query.strip():
        return (
            "No error details were provided.\n\n"
            "Please enter an error message, status code, or log."
        )

    text = query.strip()
    lower_text = text.lower()

    # Detect HTTP status codes.
    for code, details in DOCUMENTATION.items():
        pattern = rf"(?<!\d){re.escape(code)}(?!\d)"

        if re.search(pattern, text):
            return format_documentation(details)

    # Detect common connection and programming errors.
    error_guidance = [
        (
            ["connectionerror", "connection error", "failed to establish a new connection"],
            "Connection Error",
            "The application could not establish a connection to the server.",
            [
                "Verify the API URL and hostname.",
                "Check internet connectivity and DNS resolution.",
                "Confirm that the server is running and reachable.",
                "Check proxy, firewall, and network settings."
            ]
        ),
        (
            ["timeout", "timed out", "readtimeout", "connecttimeout"],
            "Timeout Error",
            "The operation did not complete within the configured time.",
            [
                "Check network latency and server availability.",
                "Review connection and read timeout settings.",
                "Check whether the server or upstream service is overloaded.",
                "Retry cautiously with a reasonable timeout."
            ]
        ),
        (
            ["sslerror", "ssl error", "certificate verify failed", "tls error"],
            "SSL/TLS Error",
            "A secure HTTPS connection could not be established or verified.",
            [
                "Check whether the server certificate is valid and unexpired.",
                "Verify the system date and time.",
                "Check the certificate chain and hostname.",
                "Update trusted certificates when appropriate."
            ]
        ),
        (
            ["jsondecodeerror", "json decode error", "invalid json", "json.decoder"],
            "JSON Parsing Error",
            "The application could not parse the supplied JSON data.",
            [
                "Check the JSON syntax and quotation marks.",
                "Inspect the actual response body before parsing it.",
                "Verify the response Content-Type header.",
                "Handle empty or non-JSON responses safely."
            ]
        ),
        (
            ["keyerror", "key error"],
            "Python KeyError",
            "The code attempted to access a dictionary key that does not exist.",
            [
                "Check the dictionary's available keys.",
                "Verify that the expected field exists in the API response.",
                "Use dict.get() when a missing key is acceptable.",
                "Handle missing or optional fields explicitly."
            ]
        ),
        (
            ["typeerror", "type error"],
            "Python TypeError",
            "An operation or function received a value of an incompatible type.",
            [
                "Check the types of the values involved.",
                "Verify function arguments and return values.",
                "Inspect data received from the API.",
                "Convert values explicitly when appropriate."
            ]
        ),
        (
            ["valueerror", "value error"],
            "Python ValueError",
            "A function received a value of the correct general type but an invalid value.",
            [
                "Inspect the value that caused the exception.",
                "Validate user input before processing it.",
                "Check conversion operations such as int() or float().",
                "Handle invalid values with appropriate exceptions."
            ]
        ),
        (
            ["attributeerror", "attribute error"],
            "Python AttributeError",
            "The code tried to access an attribute that the object does not provide.",
            [
                "Check the object's actual type.",
                "Verify the attribute or method name.",
                "Check whether a variable unexpectedly contains None.",
                "Review the object or library documentation."
            ]
        ),
        (
            ["modulenotfounderror", "no module named", "importerror"],
            "Python Import Error",
            "Python could not import a requested module or dependency.",
            [
                "Verify the package is installed in the active virtual environment.",
                "Confirm VS Code is using the intended Python interpreter.",
                "Check the spelling of the module name.",
                "Review the project's dependency requirements."
            ]
        )
    ]

    for keywords, title, meaning, checks in error_guidance:
        if any(keyword in lower_text for keyword in keywords):
            details = {
                "title": title,
                "meaning": meaning,
                "checks": checks
            }
            return format_documentation(details)

    return (
        "No exact match was found in the local troubleshooting knowledge base.\n\n"
        "Recommended checks:\n"
        "- Inspect the complete error message and traceback.\n"
        "- Check the API documentation and response body.\n"
        "- Review the submitted code and relevant logs.\n"
        "- Verify the network, authentication, and request data.\n\n"
        "This result is general guidance, not a confirmed diagnosis."
    )


def format_documentation(details: dict) -> str:
    """Format troubleshooting information as a readable report."""

    checks = "\n".join(
        f"- {check}" for check in details["checks"]
    )

    return (
        f"{details['title']}\n"
        f"{details['meaning']}\n\n"
        f"Recommended checks:\n{checks}"
    )