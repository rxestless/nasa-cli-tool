from main import Asteroid, extract_asteroids, filter_sort, convert_tabular
import json
def test_extracted_asteroids():
    sample_json = {
        "near_earth_objects": {
            "2026-12-30": [
                {
                    "id": "2005693",
                    "name": "5693 (1993 EA)",
                    "is_potentially_hazardous_asteroid": True,
                    "close_approach_data": [
                        {
                            "close_approach_date_full": "2026-Dec-30 10:21",
                            "miss_distance": {"kilometers": "7939188.10"},
                            "relative_velocity": {"kilometers_per_second": "17.22"},
                        }
                    ],
                    "estimated_diameter": {
                        "kilometers": {"estimated_diameter_max": 2.618}
                    },
                }
            ]
        }
    }
    result = extract_asteroids(sample_json)
    assert result[0].id == '2005693'
    assert result[0].name == '5693 (1993 EA)'
    assert result[0].is_hazardous == True
    assert result[0].date_time == "2026-Dec-30 10:21"
    assert result[0].dist_in_km == float("7939188.10")
    assert result[0].rel_velocity_in_kmps == float("17.22")


def test_filter_sort():
    a1 = Asteroid('100', 'XYZ', '2026-Dec-24 10:00', False, "7939188.10", "17.22", '2.6184240349')
    a2 = Asteroid('101', 'XYA', '2026-Dec-27 20:00', True, "7679188.10", "24.22", '3.2145640349')

    filter_sort([a2,a1], hazardous = True, sort= False) == [a2]
    filter_sort([a2, a1], sort = True, hazardous = False) == [a1, a2]

def test_table():
    a1 = Asteroid('100', 'XYZ', '2026-Dec-24 10:00', False, "7939188.10", "17.22", '2.6184240349')
    convert = convert_tabular([a1])
    assert '100' in convert
    assert "7.93919e+06" in convert
