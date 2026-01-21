class Solution:
    def validateCoupons(self, code: List[str], businessLine: List[str], isActive: List[bool]) -> List[str]:
        valid_categories = {"electronics", "grocery", "pharmacy", "restaurant"}
        category_order = {"electronics": 0, "grocery": 1, "pharmacy": 2, "restaurant": 3}
        
        valid_coupons = []
        
        for i in range(len(code)):
            # Check if active
            if not isActive[i]:
                continue
            
            # Check if businessLine is valid
            if businessLine[i] not in valid_categories:
                continue
            
            # Check if code is non-empty and alphanumeric with underscores
            if not code[i]:
                continue
            
            is_valid_code = True
            for c in code[i]:
                if not (c.isalnum() or c == '_'):
                    is_valid_code = False
                    break
            
            if is_valid_code:
                valid_coupons.append((category_order[businessLine[i]], code[i]))
        
        # Sort by category first, then by code
        valid_coupons.sort()
        
        return [coupon[1] for coupon in valid_coupons]