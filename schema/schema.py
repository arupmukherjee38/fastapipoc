from pydantic import BaseModel,Field,root_validator
from typing import Optional,List,Union

class PoliceStationSchema(BaseModel):
    stationName: str
    address: str
    class Config:
        schema_extra = {
            "example": {
                "stationName": "Central Police Station",
                "address": "MG Road, City Center"
            }
        }

class LocationSchema(BaseModel):
    bothNum: str
    address: str
    policystation: List[PoliceStationSchema]
    class Config:
        schema_extra = {
            "example": {
                "bothNum": "B-12",
                "address": "Sector 5, Kolkata",
                "policystation": [PoliceStationSchema.Config.schema_extra["example"]]
            }
        }

class PartySchema(BaseModel):
    partyname: str
    symbol: str
    class Config:
        schema_extra = {
            "example": {
                "partyname": "Bjp Party",
                "symbol": "lotus"
            }
        }

class RequestSchema(BaseModel):
    voterId: str = Field(..., max_length=8)
    voterName: str =Field(None, max_length=8)
    votingPlace: LocationSchema
    parties: Optional[PartySchema]

    class Config:
        schema_extra = {
            "example": {
                "voterId": "V1234567",
                "voterName": "Arup",
                "votingPlace": LocationSchema.Config.schema_extra["example"],
                "parties": PartySchema.Config.schema_extra["example"]
            }
        }

    
