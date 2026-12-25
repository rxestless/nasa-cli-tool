import requests
import argparse
from tabulate import tabulate

# handles api and requests
class NeoClient:
    BASE_URL = "https://api.nasa.gov/neo/rest/v1"
    def __init__(self, api_key="DEMO_KEY"):
        self.api_key = api_key
    def get_response(self, start_date, end_date):
        url = f"{self.BASE_URL}/feed"
        para = {'start_date': start_date, 'end_date': end_date, 'api_key': self.api_key}
        try:
            r = requests.get(url, params=para)
            r.raise_for_status()
            data = r.json()
            if r.status_code == 200:
                return data
            else:
                raise ValueError(f"NASA API returned status {r.status_code}")
        except requests.exceptions.HTTPError as http_error:
            match r.status_code:
                case 400 :
                    raise ValueError("Bad Request\nPlease check your input")
                case 401 :
                    raise ValueError("Unauthorized\nInvalid API Key")
                case 403 :
                    raise ValueError("Forbidden\nAccess Denied")
                case 500 :
                    raise ValueError("Internal server error\nPlease try again later")
                case 502 :
                    raise ValueError("Bad gateway\nInvalid response from server")
                case 503 :
                    raise ValueError("Service unavailable\nServer is down")
                case 504 :
                    raise ValueError("Gateway Timeout\nNo Response from server")
                case _ :
                    raise ValueError(f"HTTP error occured\n{http_error}")
        except requests.exceptions.ConnectionError:
            raise ValueError("Connection Error\nCheck your internet connection")
        except requests.exceptions.Timeout:
            raise ValueError("Timeout Error\nRequest Timed out")
        except requests.exceptions.TooManyRedirects:
            raise ValueError("Too many redirects\nCheck the URL")
        except requests.exceptions.RequestException as req_error:
            raise ValueError(f"Request error:\n{req_error}")

class Asteroid:
    def __init__(self, id, name, date_time, is_hazardous, dist_in_km, rel_velocity_in_kmps, estimated_max_diameter_in_km):
        self.id = id
        self.name = name
        self.date_time = date_time
        self.is_hazardous = is_hazardous
        self.dist_in_km = dist_in_km
        self.rel_velocity_in_kmps = rel_velocity_in_kmps
        self.estimated_max_diameter_in_km = estimated_max_diameter_in_km
    @classmethod
    def extract_dict(cls, item):
        val = item['close_approach_data'][0]
        return cls(
            item['id'],
            item['name'],
            val['close_approach_date_full'],
            item['is_potentially_hazardous_asteroid'],
            float(val['miss_distance']['kilometers']),
            float(val['relative_velocity']['kilometers_per_second']),
            float(item['estimated_diameter']['kilometers']['estimated_diameter_max'])
        )
    def __str__(self):
        return f"""
        Id = {self.id},
        Name = {self.name},
        Date and time of closest approach = {self.date_time},
        is_hazardous = {self.is_hazardous},
        dist_in_km = {self.dist_in_km} km,
        rel_velocity_in_kmps = {self.rel_velocity_in_kmps} km/s,
        estimated_max_diameter_in_km = {self.estimated_max_diameter_in_km} km
        """

def extract_asteroids(data):
    asteroids = []
    for items in data["near_earth_objects"].values():
        for item in items:
            asteroids.append(Asteroid.extract_dict(item))
    return asteroids


def convert_tabular(data):
    headers = ['Id', 'Name', 'Date and Time', 'Is Hazardous', 'Distance (km)', 'Relative Velocity (km/s)', 'Estimated max diameter (km)']
    table = []
    for value in data:
        table.append(
            [value.id,
            value.name,
            value.date_time,
            "Yes" if value.is_hazardous else "No",
            value.dist_in_km,
            value.rel_velocity_in_kmps,
            value.estimated_max_diameter_in_km]
        )
    return tabulate(table, headers, tablefmt="rounded_grid")

def filter_sort(data, hazardous=False, sort=False):
    if hazardous:
        data = [asteroid for asteroid in data if asteroid.is_hazardous]
    if sort:
        data = sorted(data, key=lambda a: int(a.id))
    return data

def main():
    parser = argparse.ArgumentParser(prog="asteroid-info", description="A CLI Asteroid information tool")

    h = NeoClient("DEMO_KEY")
    parser.add_argument('--hazardous', action='store_true', help="Only shows asteroids that are hazardous")
    parser.add_argument('-s', '--sort', action = 'store_true', help="Sorts asteroids based on their id's")
    args = parser.parse_args()

    # list containing all asteroids
    ext_ast = extract_asteroids(h.get_response("2026-12-25", "2026-12-31"))

    # filters and sorts based on CLI args
    ext_ast = filter_sort(ext_ast, hazardous=args.hazardous, sort=args.sort)
    table = convert_tabular(ext_ast)
    print(table)
if __name__ == '__main__':
    main()
