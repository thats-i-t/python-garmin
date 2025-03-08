import datetime
from datetime import timezone
import json
import logging
import os
import sys
from getpass import getpass
from pathlib import Path
import readchar
import requests
from garth.exc import GarthHTTPError
from dotenv import load_dotenv

startdate = datetime.date(2025, 4, 4) # cycling
# startdate = datetime.date(2025, 3, 9) # cycling
# startdate = datetime.date(2025, 3, 8)
# startdate = datetime.date(2025, 3, 5)
# startdate = datetime.date(2025, 2, 14)
enddate = startdate

workspaceDir = Path(__file__).parent.parent

# Token storage for login
tokenstore_oli = os.path.join(workspaceDir, ".garminconnect_oli")
tokenstore_jenny = os.path.join(workspaceDir, ".garminconnect_jenny")

# Add the local package to sys.path
package_path = os.path.join(workspaceDir, "garminconnect")
sys.path.append(package_path)
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from garminconnect import (
    Garmin,
    GarminConnectAuthenticationError,
    GarminConnectConnectionError,
    GarminConnectTooManyRequestsError,
)


def login_with_token(tokenstore):    
    garmin = Garmin()
    garmin.login(tokenstore)
    return garmin
        
def login(email, password, tokenstore):
    def get_mfa():
        """Get MFA."""
        return input("MFA one-time code: ")
    garmin = Garmin(email=email, password=password, is_cn=False, prompt_mfa=get_mfa)
    garmin.login()
    garmin.garth.dump(tokenstore)            
    return garmin

def downloadFile(api, startdate, enddate, filename):

    # Possible values are: cycling, running, swimming, multi_sport, fitness_equipment, hiking, walking, other
    activities = api.get_activities_by_date(
        startdate.isoformat(), enddate.isoformat(), 'running')
    
    if not activities:
        activities = api.get_activities_by_date(
            startdate.isoformat(), enddate.isoformat(), 'cycling')

    activity = activities[0] # use only first one that is found

    activity_start_time = datetime.datetime.strptime(
        activity["startTimeLocal"], "%Y-%m-%d %H:%M:%S"
    ).strftime(
        "%d-%m-%Y"
    )  # Format as DD-MM-YYYY, for creating unique activity names for scraping
    activity_id = activity["activityId"]
    activity_name = activity["activityName"]
    # display_text(activity)


    # print(
    #     f"api.download_activity({activity_id}, dl_fmt=api.ActivityDownloadFormat.GPX)"
    # )
    # gpx_data = api.download_activity(
    #     activity_id, dl_fmt=api.ActivityDownloadFormat.GPX
    # )
    # output_file = f"/{str(activity_name)}_{str(activity_start_time)}_{str(activity_id)}.gpx"
    # output_file = downloadDir + "/download.gpx"
    # with open(output_file, "wb") as fb:
    #     fb.write(gpx_data)
    # print(f"Activity data downloaded to file {output_file}")


    print(
        f"api.download_activity({activity_id}, dl_fmt=api.ActivityDownloadFormat.TCX)"
    )
    tcx_data = api.download_activity(
        activity_id, dl_fmt=api.ActivityDownloadFormat.TCX
    )
    # output_file = f"/{str(activity_name)}_{str(activity_start_time)}_{str(activity_id)}.tcx"
    output_file = filename
    with open(output_file, "wb") as fb:
        fb.write(tcx_data)
    print(f"Activity data downloaded to file {output_file}")


    # print(
    #     f"api.download_activity({activity_id}, dl_fmt=api.ActivityDownloadFormat.ORIGINAL)"
    # )
    # zip_data = api.download_activity(
    #     activity_id, dl_fmt=api.ActivityDownloadFormat.ORIGINAL
    # )
    # output_file = f"./{str(activity_name)}_{str(activity_start_time)}_{str(activity_id)}.zip"
    # output_file = filename
    # with open(output_file, "wb") as fb:
    #     fb.write(zip_data)
    # print(f"Activity data downloaded to file {output_file}")


    # print(
    #     f"api.download_activity({activity_id}, dl_fmt=api.ActivityDownloadFormat.CSV)"
    # )
    # csv_data = api.download_activity(
    #     activity_id, dl_fmt=api.ActivityDownloadFormat.CSV
    # )
    # output_file = f"./{str(activity_name)}_{str(activity_start_time)}_{str(activity_id)}.csv"
    # output_file = filename
    # with open(output_file, "wb") as fb:
    #     fb.write(csv_data)
    # print(f"Activity data downloaded to file {output_file}")
    
    

print(sys.executable) # For debugging only
    
load_dotenv("passwords.env")

email = os.getenv("OLI_EMAIL")
password = os.getenv("OLI_PW")
# api = login(email, password, tokenstore_oli)
api = login_with_token(tokenstore_oli)
print("Logged in successfully")
downloadFile(api, startdate, enddate, os.path.join(workspaceDir, "_data_tmp/data_oli.tcx"))
print("Download successful")


email = os.getenv("JENNY_EMAIL")
password = os.getenv("JENNY_PW")
# api = login(JENNY_EMAIL, JENNY_PW, tokenstore_jenny)
api = login_with_token(tokenstore_jenny)
print("Logged in successfully")
downloadFile(api, startdate, enddate, os.path.join(workspaceDir, "_data_tmp/data_jenny.tcx"))
print("Download successful")
