import logging


# =========================
# CONFIG LOGGING
# =========================
logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


# =========================
# CUSTOM EXCEPTIONS
# =========================
class InvalidAmountError(Exception):
    """Raised when amount is <= 0 or invalid."""
    pass


class InsufficientBalanceError(Exception):
    """Raised when balance is not enough for transfer."""
    pass


# =========================
# LOGGER CLASS
# =========================
class TransactionLogger:
    """Handles all logging actions for wallet system."""

    @staticmethod
    def log_info(message):
        logging.info(message)

    @staticmethod
    def log_error(message):
        logging.error(message)

    @staticmethod
    def log_warning(message):
        logging.warning(message)


# =========================
# WALLET CLASS
# =========================
class Wallet:
    """
    Wallet class simulating MoMo wallet system.
    Handles deposit, transfer, balance checking.
    """

    def __init__(self):
        self.balance = 0

    def deposit(self, amount):
        """
        Deposit money into wallet.
        """
        try:
            amount = int(amount)

            if amount <= 0:
                raise InvalidAmountError()

            self.balance += amount

            TransactionLogger.log_info(
                f"Deposit successful: +{amount} VND. "
                f"Current Balance: {self.balance}"
            )

            print(f"\nNạp tiền thành công: +{amount:,} VND")
            print(f"Số dư hiện tại: {self.balance:,} VND")

        except ValueError:
            TransactionLogger.log_error(
                "ValueError: Invalid numeric input for deposit."
            )
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

        except InvalidAmountError:
            TransactionLogger.log_error(
                f"InvalidAmountError: Attempted to process "
                f"{amount} VND."
            )
            print("Lỗi: Số tiền phải lớn hơn 0.")

    def transfer(self, phone, amount):
        """
        Transfer money to another user.
        """
        try:
            amount = int(amount)

            if amount <= 0:
                raise InvalidAmountError()

            if len(phone) != 10 or not phone.isdigit():
                print("Lỗi: Số điện thoại không hợp lệ.")
                return

            if amount > self.balance:
                raise InsufficientBalanceError()

            if amount >= 10_000_000:
                TransactionLogger.log_warning(
                    f"High value transaction detected: "
                    f"{amount} VND to {phone}"
                )

            self.balance -= amount

            TransactionLogger.log_info(
                f"Transfer successful: -{amount} VND to {phone}. "
                f"Current Balance: {self.balance}"
            )

            print(f"\nChuyển tiền thành công tới {phone}")
            print(f"Số tiền đã chuyển: {amount:,} VND")
            print(f"Số dư còn lại: {self.balance:,} VND")

        except ValueError:
            TransactionLogger.log_error(
                "ValueError: Invalid numeric input for transfer."
            )
            print("Lỗi: Vui lòng nhập số tiền hợp lệ.")

        except InvalidAmountError:
            TransactionLogger.log_error(
                f"InvalidAmountError: Attempted to process "
                f"{amount} VND."
            )
            print("Lỗi: Số tiền phải lớn hơn 0.")

        except InsufficientBalanceError:
            TransactionLogger.log_error(
                f"InsufficientBalanceError: Attempted to transfer "
                f"{amount} VND with balance {self.balance} VND."
            )
            print("Giao dịch thất bại: Số dư của bạn không đủ.")

    def check_balance(self):
        """
        Display current balance.
        """
        TransactionLogger.log_info(
            f"Balance checked. Current Balance: {self.balance}"
        )

        print("\n--- SỐ DƯ VÍ MOMO ---")
        print(f"Số dư hiện tại: {self.balance:,} VND")


# =========================
# MENU FUNCTION
# =========================
def display_menu():
    print("\n========== VÍ MOMO GIẢ LẬP ==========")
    print("1. Nạp tiền")
    print("2. Chuyển tiền")
    print("3. Xem số dư")
    print("4. Thoát")
    print("=====================================")


# =========================
# MAIN PROGRAM
# =========================
def main():
    wallet = Wallet()

    while True:
        display_menu()
        choice = input("Chọn chức năng (1-4): ")

        match choice:
            case "1":
                print("\n--- NẠP TIỀN ---")
                amount = input("Nhập số tiền: ")
                wallet.deposit(amount)

            case "2":
                print("\n--- CHUYỂN TIỀN ---")
                phone = input("Nhập số điện thoại: ")
                amount = input("Nhập số tiền: ")
                wallet.transfer(phone, amount)

            case "3":
                wallet.check_balance()

            case "4":
                TransactionLogger.log_info("System shutdown")
                print("Cảm ơn bạn đã sử dụng dịch vụ!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    main()