from pydantic import BaseModel, Field, computed_field , field_validator
from typing import Literal, Annotated
from config.city_tier import tier_1_cities, tier_2_cities
class UserInput(BaseModel):

    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the user')]
    # weight must be in kilograms. Reject unrealistically large values to catch inputs in grams.
    weight: Annotated[float, Field(..., gt=0, le=300, description='Weight of the user in kg (not grams)')]
    # height in meters; require a reasonable minimum so BMI is valid
    height: Annotated[float, Field(..., ge=0.5, lt=2.5, description='Height of the user in meters')]
    income_lpa: Annotated[float, Field(..., gt=0, description='Annual salary of the user in lpa')]
    smoker: Annotated[bool, Field(..., description='Is user a smoker')]
    city: Annotated[str, Field(..., description='The city that the user belongs to')]
    occupation: Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'], Field(..., description='Occupation of the user')]
    
    @field_validator('city')
    @classmethod
    def normalize_city(cls, v: str) -> str:
        return v.strip().title()
    
    @field_validator('weight')
    @classmethod
    def check_weight_units(cls, v: float) -> float:
        # If the client accidentally supplies weight in grams (a common mistake),
        # it will be a large integer like 700+. We reject and show an explicit message
        # so the caller can correct the units instead of silently converting.
        if v > 300:
            raise ValueError(
                "weight looks unrealistic for kilograms. Provide weight in kilograms (kg). "
                "If you supplied grams, convert to kg (e.g. 761 g -> 0.761)."
            )
        return v
     
    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight/(self.height**2)
    
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"
        
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        return "senior"
    
    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3