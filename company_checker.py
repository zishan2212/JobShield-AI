from urllib.parse import urlparse
import re


def check_company(company_website, recruiter_email):

    warnings = []

    # ----------------------------------
    # 1. CHECK WEBSITE
    # ----------------------------------

    if not company_website.strip():

        warnings.append("Company website was not provided.")

        website_domain = None

    else:

        website = company_website.strip()

        if not website.startswith(("http://", "https://")):
            website = "https://" + website

        parsed_url = urlparse(website)

        website_domain = parsed_url.netloc.lower()

        if (
            not website_domain
            or "." not in website_domain
            or " " in website_domain
        ):

            warnings.append("Invalid company website URL.")

            website_domain = None

    # ----------------------------------
    # 2. CHECK RECRUITER EMAIL
    # ----------------------------------

    if not recruiter_email.strip():

        warnings.append("Recruiter email was not provided.")

        email_domain = None

    else:

        email = recruiter_email.strip().lower()

        email_pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

        if not re.match(email_pattern, email):

            warnings.append("Invalid recruiter email address.")

            email_domain = None

        else:

            email_domain = email.split("@")[1]

    # ----------------------------------
    # 3. COMPARE DOMAINS
    # ----------------------------------

    if website_domain and email_domain:

        if website_domain != email_domain:

            warnings.append(
                "Recruiter email domain does not match company website."
            )

            
    #result 

    return {
        "website_domain": website_domain,
        "email_domain": email_domain,
        "warnings": warnings
    }