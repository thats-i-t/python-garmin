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

startdate = datetime.date(2022, 1, 1)
# enddate = startdate
enddate = datetime.date(2026, 3, 29)

blacklist = [19712052716, 0, 0] # Files die zu groß sind

workspaceDir = Path(__file__).parent.parent

targetDir = "_database_oli"
tokenstore = os.path.join(workspaceDir, ".garminconnect_oli") # Token storage for login

# targetDir = "_database_jenny"
# tokenstore = os.path.join(workspaceDir, ".garminconnect_jenny") #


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

def update_db(api, startdate, enddate, folder):

    activities = api.get_activities_by_date(
        startdate.isoformat(), enddate.isoformat())

    # activity = activities[0] # use only first one that is found
    for activity in activities:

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

        filename = str(activity_id) + ".tcx"
        file = os.path.join(folder, filename)
        if os.path.isfile(file):
            print("Datei mit ID " + str(activity_id) + " existiert schon.")
        elif activity_id in blacklist:
            print("Datei mit ID " + str(activity_id) + " ist in Blacklist enthalten.")            
        else:
            print("Datei existiert nicht.")
            print(
                f"api.download_activity({activity_id}, dl_fmt=api.ActivityDownloadFormat.TCX)"
            )
            tcx_data = api.download_activity(
                activity_id, dl_fmt=api.ActivityDownloadFormat.TCX
            )
            print("download done")
            
            # output_file = f"/{str(activity_name)}_{str(activity_start_time)}_{str(activity_id)}.tcx"
            output_file = file
            with open(output_file, "wb") as fb:
                fb.write(tcx_data)
            print(f"Activity data saved to file {output_file}")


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
api = login_with_token(tokenstore)
print("Logged in successfully")
update_db(api, startdate, enddate, os.path.join(workspaceDir, targetDir))
print("Download successful")

