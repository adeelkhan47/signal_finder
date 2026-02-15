import requests
from datetime import datetime

def extract_earthquakes(data):
    results = []

    for i, feature in enumerate(data["features"], start=1):
        properties = feature.get("properties", {})
        geometry = feature.get("geometry", {})
        coordinates = geometry.get("coordinates", [None, None, None])

        # Merge everything into one dictionary
        earthquake_dict = {
            "id": feature.get("id"),
            **properties,  # unpack ALL properties automatically
            "longitude": coordinates[0],
            "latitude": coordinates[1],
            "depth": coordinates[2],
        }

        # Print all values
        # print(f"\nEarthquake #{i}")
        # print("-" * 50)
        final_data = {}
        for key, value in earthquake_dict.items():
            final_data[key] = str(value)
            # print(f"{key}: {value}")

        # Append to list
        results.append(final_data)

    return results

def fetch_earthquakes(
    starttime,
    endtime,
    minlatitude,
    maxlatitude,
    minlongitude,
    maxlongitude,
    minmagnitude=3,
    maxmagnitude=10,
    eventtype="earthquake",
    orderby="time",
    region="world"
):
    base_url = "https://earthquake.usgs.gov/fdsnws/event/1/query.geojson"

    if region == "world":
        params = {
            "starttime": starttime,
            "endtime": endtime,
            "minmagnitude": minmagnitude,
            "maxmagnitude": maxmagnitude,
            "eventtype": eventtype,
            "orderby": orderby
        }
    elif region == "region":
        params = {
            "starttime": starttime,
            "endtime": endtime,
            "minlatitude": minlatitude,
            "maxlatitude": maxlatitude,
            "minlongitude": minlongitude,
            "maxlongitude": maxlongitude,
            "minmagnitude": minmagnitude,
            "maxmagnitude": maxmagnitude,
            "eventtype": eventtype,
            "orderby": orderby
        }


    response = requests.get(base_url, params=params)
    response.raise_for_status()

    return response.json()


def print_earthquakes(data):
    features = data.get("features", [])

    print(f"\nTotal Earthquakes Found: {len(features)}\n")

    for i, feature in enumerate(features, start=1):


        for key, value in feature["properties"].items():
            print(f"{key}: {value}")

        break
        # props = eq["properties"]
        # coords = eq["geometry"]["coordinates"]
        #
        # magnitude = props.get("mag")
        # title = props.get("title")
        # place = props.get("place")
        # time_ms = props.get("time")
        #
        # # Convert timestamp
        # time_readable = datetime.utcfromtimestamp(time_ms / 1000)
        #
        # longitude, latitude, depth = coords
        #
        # print(f"Earthquake #{i}")
        # print(f"Name      : {title}")
        # print(f"Magnitude : {magnitude}")
        # print(f"Location  : {place}")
        # print(f"Time (UTC): {time_readable}")
        # print(f"Latitude  : {latitude}")
        # print(f"Longitude : {longitude}")
        # print(f"Depth (km): {depth}")
        # print("-" * 50)


if __name__ == "__main__":
    data = fetch_earthquakes(
        starttime="2026-01-15 00:00:00",
        endtime="2026-02-14 23:59:59",
        minlatitude=-37.951,
        maxlatitude=30.498,
        minlongitude=-6.719,
        maxlongitude=57.266,
        minmagnitude=3,
        maxmagnitude=10,
    )
    extract_earthquakes(data)
