import json
from datetime import datetime, timedelta, timezone



now = datetime.now()
now_tz = datetime.now(tz=timezone(timedelta(hours=1)))

class DatetimeEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, datetime):
            try:
                offset = obj.utcoffset().seconds
            except AttributeError:
                offset = None

            return {
                    "_meta": "datetime",
                    "data": obj.timetuple()[:6] + (obj.microsecond,),
                    "utfoffset": offset,
                    }
        return super().default(obj)

def object_hook(obj):
    try:
        if obj["_meta"] == "datetime":
            if obj["utcoffset"] is None:
                tz = None
            else:
                tz = timezone(timedelta(seconds=obj["utcoffset"]))
            return datetime(*obj["data"], tzinfo=tz)
    except KeyError:
        return obj

data = {
        "a_int": 42,
        "a_float": 3.14159265,
        "a_datetime": now,
        "a_datetime_tz": now_tz,
        }

json_data = json.dumps(data, indent=4, cls=DatetimeEncoder)
print(json_data)

data_out = json.loads(json_data, object_hook=object_hook)
print(data_out)

