import phonenumbers
import opencage
import folium
from phonenumber import number
from phonenumbers import geocoder
pepnumber = phonenumbers.parse(number)
Location = geocoder.description_for_number(pepnumber,"en")
print(Location)

from phonenumbers import carrier
service_pro = phonenumbers.parse(number)
print(carrier.name_for_number(service_pro,"en"))
from opencage.geocoder import OpenCageGeocode
key = '53dd9672e76c45a5953693b5a549e0ae'
geocoder = OpenCageGeocode(key)
query = str(Location)
results = geocoder.geocode(query)
# print(results)
lat = results[0]['geometry']['lat']
lng = results[0]['geometry']['lng']
print(lat,lng)
myMap = folium.Map(Location = [lat,lng],zoom_start = 9)
folium.Marker([lat,lng],popup=Location).add_to(myMap)
myMap.save('mylocation.html')








