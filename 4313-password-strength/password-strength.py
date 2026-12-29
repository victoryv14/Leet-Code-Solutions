class Solution:
    def passwordStrength(self, password: str) -> int:
        seen = []
        strenght = 0
        for char in password:
            if char not in seen :
                if char >= 'a' and char <= 'z':
                    seen.append(char)
                    strenght += 1
                elif char >= 'A' and char <= 'Z':
                    seen.append(char)
                    strenght += 2
                elif char >= '0' and char <=  '9':
                    seen.append(char)
                    strenght += 3
                else :
                    seen.append(char)
                    strenght += 5
        return strenght