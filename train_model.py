import pickle
class SalaryModel:
    def __init__(self):
        self.base = 20000
        self.exp_coeff = 5000
        self.skill_coeff = 2000

    def predict(self, years_of_experience, skill_level):
        return self.base + (years_of_experience * self.exp_coeff) + (skill_level * self.skill_coeff)

model = SalaryModel()

with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

print("model work completed")
