"""
Phân tích và thiết kế giải pháp:
    Sơ đồ cấu trúc:
        - Champion (ABC): Là lớp cha trừu tượng đóng vai trò khuôn mẫu.
        - Warrior và Mage: Là các lớp con cụ thể, kế thừa từ Champion.
        sử dụng các thuộc tính cơ bản (id, name, hp, atk) và thực thi 
        (override) phương thức calculate_skill_damage() theo logic 
        riêng của từng hệ.

    Phân tích đa hình:
        - calculate_skill_damage() thể hiện tính đa hình vì mỗi hệ tướng 
        định nghĩa công thức tính sát thương khác nhau. Khi hệ thống 
        duyệt danh sách tướng và gọi hàm này, nó không cần quan tâm tướng 
        đó là gì.
        -> Lợi ích: Khi muốn thêm hệ tướng mới như Assassin hay Ranger, 
        ta chỉ cần tạo class mới, kế thừa Champion và ghi đè calculate_skill_damage()

    Phân tích Nạp chồng toán tử:
        - __add__ được thiết kế để kiểm tra kiểu dữ liệu đầu vào. Nếu là một đối tượng 
        Champion khác, nó cộng get_combat_power() của hai tướng. Nếu là số (int/float), 
        nó cộng giá trị đó vào chiến lực hiện tại.
"""

# Triển khai code
from abc import ABC, abstractmethod

class Champion(ABC):
    """Lớp cha trừu tượng quản lý khuôn mẫu của mọi quân cờ."""
    def __init__(self, champion_id, name, base_hp, base_atk):
        self.champion_id = champion_id
        self.name = name
        # Bẫy 2: Đưa về giá trị mặc định là 100 nếu <= 0
        self.base_hp = base_hp if base_hp > 0 else 100
        self.base_atk = base_atk if base_atk > 0 else 100

    @abstractmethod
    def calculate_skill_damage(self):
        """Bắt buộc các lớp con phải ghi đè logic tính sát thương riêng."""
        pass

    def get_combat_power(self):
        """Tính chiến lực theo công thức: Máu + (Sát thương kỹ năng * 1.5)."""
        return self.base_hp + (self.calculate_skill_damage() * 1.5)

    def __add__(self, other):
        """Nạp chồng toán tử + để cộng dồn chiến lực."""
        val = other.get_combat_power() if isinstance(other, Champion) else other
        return self.get_combat_power() + val
    
    def __radd__(self, other):
        # Xử lý khi viết: number + champion (Cần thiết cho tổng dồn)
        return self.__add__(other)

    def __gt__(self, other):
        """Nạp chồng toán tử > để so sánh chiến lực."""
        return self.get_combat_power() > other.get_combat_power()

    def __str__(self):
        return f"{self.champion_id} - {self.name}"

# --- Các lớp con cụ thể ---
class Warrior(Champion):
    def __init__(self, champion_id, name, hp, atk, shield_bonus):
        super().__init__(champion_id, name, hp, atk)
        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return (self.base_atk * 2) + self.shield_bonus

class Mage(Champion):
    def __init__(self, champion_id, name, hp, atk, ability_power):
        super().__init__(champion_id, name, hp, atk)
        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return self.base_atk * self.ability_power
    
def menu():
    print("""
    --- RIKKEI RPG AUTO-BATTLER MANAGER ---
1. Hiển thị bể tướng 
2. Thêm tướng 
3. So sánh 
4. Tổng chiến lực 
5. Thoát
          """)

def main():
    champion_pool = {
        "WAR01": Warrior("WAR01", "Rikkei Knight", 1200, 300, 150),
        "WAR02": Warrior("WAR02", "Steel Guardian", 1500, 250, 200),
        "MAG01": Mage("MAG01", "Rikkei Wizard", 800, 500, 1.5)
    }

    while True:
        menu()
        choice = input("Chọn chức năng(1-5): ")

        match choice:
            case "1":
                if not champion_pool:
                    print("Không có dữ liệu")
                    continue

                print(f"{'Mã':<7} | {'Tên tướng':<18} | {'Hệ':<8} | {'HP':<5} | {'ATK':<5} | {'Chỉ số riêng':<15} | {'Chiến lực'}")
                for c in champion_pool.values():
                    val = c.shield_bonus if isinstance(c, Warrior) else c.ability_power
                    key = "Armor" if isinstance(c, Warrior) else "Mana"
                    print(f"{c.champion_id:<7} | {c.name:<18} | {type(c).__name__:<8} | {c.base_hp:<5} | {c.base_atk:<5} | {f'{key}: {val}':<15} | {c.get_combat_power():.0f}")
            case "2":
                try:
                    sys_type = input("Chọn hệ (1 - Warrior, 2 - Mage): ").strip()
                    if not sys_type:
                        print("Không được bỏ trống Hệ!")
                        continue

                    c_id = input("Nhập mã tướng: ")
                    if not c_id:
                        print("Không được bỏ trống Mã tướng!")
                        continue
                    if c_id in champion_pool: 
                        raise ValueError("Mã tướng đã tồn tại!")
                    
                    name = input("Nhập tên tướng: ")
                    if not name:
                        print("Không được bỏ trống Tên tướng!")
                        continue

                    hp = int(input("Nhập HP: "))
                    if not hp:
                        print("Không được bỏ trống HP!")
                        continue

                    atk = int(input("Nhập ATK: "))
                    if not atk:
                        print("Không được bỏ trống ATK!")
                        continue
                    
                    if sys_type == '1':
                        armor = int(input("Nhập Armor: "))
                        champion_pool[c_id] = Warrior(c_id, name, hp, atk, armor)
                    else:
                        ap = float(input("Nhập Ability Power: "))
                        champion_pool[c_id] = Mage(c_id, name, hp, atk, ap)

                    print("Thêm tướng thành công!")
                except Exception as e: 
                    print(f"Lỗi: {e}")

            case "3":
                print("\n--- SO SÁNH SỨC MẠNH 2 QUÂN CỜ ---")
                id1 = input("Nhập mã tướng thứ nhất: ").strip().upper()
                id2 = input("Nhập mã tướng thứ hai: ").strip().upper()

                # Kiểm tra sự tồn tại của mã tướng
                if id1 in champion_pool and id2 in champion_pool:
                    c1 = champion_pool[id1]
                    c2 = champion_pool[id2]

                    print("Thông tin so sánh:")
                    # In thông tin chi tiết của từng tướng
                    print(f"{c1.champion_id} - {c1.name:<15} | Hệ: {type(c1).__name__:<8} | Chiến lực: {c1.get_combat_power():.0f}")
                    print(f"{c2.champion_id} - {c2.name:<15} | Hệ: {type(c2).__name__:<8} | Chiến lực: {c2.get_combat_power():.0f}")

                    # So sánh bằng toán tử > (đã nạp chồng)
                    print("Kết quả: ", end="")
                    if c1 > c2:
                        print(f"{c1.champion_id} - {c1.name} mạnh hơn {c2.champion_id} - {c2.name}.")
                    elif c2 > c1:
                        print(f"{c2.champion_id} - {c2.name} mạnh hơn {c1.champion_id} - {c1.name}.")
                    else:
                        print(f"{c1.champion_id} - {c1.name} và {c2.champion_id} - {c2.name} có sức mạnh ngang nhau.")
                else:
                    print("Lỗi: Một hoặc cả hai mã tướng không tồn tại trong bể tướng!")

            case "4":
                print("\n--- TÍNH TỔNG CHIẾN LỰC ĐỘI HÌNH RA SÂN ---")
                input_list = input("Nhập danh sách mã tướng, cách nhau bằng dấu phẩy: ").split(',')
                
                print("Danh sách đội hình:")
                total = 0
                count = 1
                
                for cid in input_list:
                    cid = cid.strip().upper() # Làm sạch mã tướng
                    if cid in champion_pool:
                        c = champion_pool[cid]
                        combat_power = c.get_combat_power()
                        
                        # Hiển thị từng tướng
                        print(f"{count}. {c.champion_id} - {c.name:<15} | Chiến lực: {combat_power:.0f}")
                        
                        # Cộng dồn chiến lực
                        total += c
                        count += 1
                    else:
                        print(f"Mã tướng {cid} không hợp lệ, bỏ qua!")
                
                print(f"Tổng chiến lực đội hình: {total:.0f}")

            case "5":
                print("Cảm ơn bạn đã sử dụng Rikkei RPG - Auto-Battler Manager!")
                break
            case _:
                print("Lựa chọn không hợp lệ!")

if __name__ == "__main__":
    main()