class Accounts:
    def collect_fee(self, student):
        if student.fee["paid"]:
            print("Fee already paid.")
        else:
            student.pay_fee()