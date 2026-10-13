from phone_utils import process_phone
from mapping import map_service, map_branch, map_qualification, map_platform


def clean(value):
    return (value or "").strip()


def transform_sm_general_bot(data):

    phone_data = process_phone(data.get("phone"))

    remarks = (
        f"Service: {clean(data.get('service'))} | "
        f"𝗖𝗢𝗠𝗠𝗘𝗡𝗧𝗦: {clean(data.get('comments'))} | "
        f"CountryCode: {phone_data['CountryCode']}"
    )

    return {
        "name": clean(data.get("name")),
        "Email": clean(data.get("email")).lower(),
        "Phone": phone_data["Phone"],
        "DesiredCourse": "",
        "NearestBranch": clean(data.get("branch")),
        "Remarks": remarks,
        "label": "15132",
        "tag": "",
        "countryPhoneCode": phone_data["CountryCode"]
    }

def transform_sm_filter_bot(data):

    phone_data = process_phone(data.get("phone"))

    campaign_id = str(data.get("campaign_id", "")).strip().lower()

    parts = campaign_id.split("_")

    nearest_branch = ""
    qualification = ""

    # Branch = everything before last 3 parts
    if len(parts) > 3:
        branch_part = "_".join(parts[:-3])
        nearest_branch = branch_part.replace("_", " ").title()

    # Qualification = 3rd item from end
    if len(parts) >= 3:

        qualification_code = parts[-3]

        qualification = map_qualification(qualification_code)

    remarks = (
        f"𝗜𝗡𝗧𝗘𝗥𝗘𝗦𝗧: {clean(data.get('interest'))} | "
        f"𝗛𝗜𝗚𝗛𝗘𝗦𝗧 𝗤𝗨𝗔𝗟𝗜𝗙𝗜𝗖𝗔𝗧𝗜𝗢𝗡: {qualification} | "
        f"CountryCode: {phone_data['CountryCode']}"
    )

    return {
        "name": clean(data.get("name")),
        "Email": "",
        "Phone": phone_data["Phone"],
        "DesiredCourse": "",
        "NearestBranch": nearest_branch,
        "Remarks": remarks,
        "label": "",
        "tag": campaign_id,
        "countryPhoneCode": phone_data["CountryCode"]
    }

def transform_sm_general_insta_bot(data):

    phone_data = process_phone(data.get("phone"))

    service_code = str(data.get("service", "")).strip()
    branch_code = str(data.get("branch", "")).strip()

    service = map_service(service_code)
    branch = map_branch(service_code, branch_code)

    remarks = (
        f"Service: {service} | "
        f"𝗖𝗢𝗠𝗠𝗘𝗡𝗧𝗦: {clean(data.get('comments'))} | "
        f"CountryCode: {phone_data['CountryCode']}"
    )

    return {
        "name": clean(data.get("name")),
        "Email": clean(data.get("email")).lower(),
        "Phone": phone_data["Phone"],
        "DesiredCourse": "",
        "NearestBranch": branch,
        "Remarks": remarks,
        "label": "15133",
        "tag":"",
        "countryPhoneCode": phone_data["CountryCode"]
    }

def transform_sm_expo_kochi(data): 

    phone_data = process_phone(data.get("phone"))

    return {
        "name": clean(data.get("name")),
        "Email": clean(data.get("email")).lower(),
        "Phone": phone_data["Phone"],
        "DesiredCourse": "",
        "NearestBranch": clean(data.get("location")),
        "Remarks": f"CountryCode: {phone_data['CountryCode']}",
        "label": "15629",
        "tag": "",
        "countryPhoneCode": phone_data["CountryCode"]
    }

def transform_sm_expo_kottayam(data): 

    phone_data = process_phone(data.get("phone"))

    return {
        "name": clean(data.get("name")),
        "Email": clean(data.get("email")).lower(),
        "Phone": phone_data["Phone"],
        "DesiredCourse": "",
        "NearestBranch": clean(data.get("location")),
        "Remarks": f"CountryCode: {phone_data['CountryCode']}",
        "label": "15630",
        "tag": "",
        "countryPhoneCode": phone_data["CountryCode"]
    }

def transform_meta_instant_forms(data):

    phone_data = process_phone(data.get("phone"))

    adset_name = clean(data.get("adset_name"))
    ad_name = clean(data.get("ad_name"))
    platform = clean(data.get("platform"))

    tag = ""
    nearest_branch = ""

    parts = adset_name.split("_")

    if len(parts) >= 1:
        tag = parts[0]

    if len(parts) >= 2:
        branch_code = parts[1]
        nearest_branch = map_branch(1, branch_code)

    ad_name = clean(data.get("ad_name")).split("_")[0]

    platform = map_platform(data.get("platform"))

    remarks = (
        f"Service: {clean(data.get('service'))} | "
        f"𝗖𝗜𝗧𝗬: {clean(data.get('city'))} | "
        f"𝗛𝗜𝗚𝗛𝗘𝗦𝗧 𝗤𝗨𝗔𝗟𝗜𝗙𝗜𝗖𝗔𝗧𝗜𝗢𝗡: {clean(data.get('qualification'))} | "
        f"CountryCode: {phone_data['CountryCode']}"
    )

    return {
        "name": clean(data.get("name")),
        "Email": clean(data.get("email")).lower(),
        "Phone": phone_data["Phone"],
        "DesiredCourse": "",
        "NearestBranch": nearest_branch,
        "Remarks": remarks,
        "label": "",
        "tag": tag,
        "countryPhoneCode": phone_data["CountryCode"],
        "ad_name": ad_name,
        "platform": platform,
        "source": "meta_instant_forms"
    }

def get_transformer(source):

    if source == "sm_general_bot":
        return transform_sm_general_bot

    if source == "sm_filter_bot":
        return transform_sm_filter_bot
    
    if source == "sm_general_insta_bot":
        return transform_sm_general_insta_bot

    if source == "meta_instant_forms":
        return transform_meta_instant_forms

    if source == "sm_expo_kochi":
        return transform_sm_expo_kochi

    if source == "sm_expo_kottayam":
        return transform_sm_expo_kottayam

    return None