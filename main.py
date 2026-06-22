class BaseVehicle :
    def __init__(self,license_plate,distance):
        self.license_plate = license_plate
        self.distance = distance
        self.__odometer=distance
        self.__efficense=0
    
    @property
    def odometer(self):
        return self.__odometer
    
    def calculate_efficiency(self):
        self.__efficense = 100-(self.__odometer*0.05)

class ElectricBus:
    def __init__(self):
        self.Mro=[]
    
    def add_car(self):
        license = input('Bạn hãy nhập vào biển số xe đăng kí:')
        
        if not len(license)==9:
                print('Bạn hãy nhập đúng định dạng')
                return
        # if license < 0:
        #         print('Biển số không được chứa số âm')
        #         return
       
        
        distance = input('Bạn hãy nhập quãng đường đã đi:')

        try:
            distance = int(distance)
           
            if distance < 0:
                print('Biển số không được chứa số âm')
                return
            
        except ValueError:
            print('Không được nhập chữ')
            return
        
        new_car = BaseVehicle(license,distance)
        new_car.calculate_efficiency()
        self.Mro.append(new_car)
        print('Thêm thành công')
        
        

manager= ElectricBus()
while True:
    print('========Smart trans menu=======')
    print('1.Khởi tạo và đăng kí lái xe ')
    print('2.Giả lập vận hành và kiểm tra hiệu suất chức năng')
    print('=======================================')

    choice = input('Hãy nhập chức năng của bạn:')

    match choice:
         case '1':
              manager.add_car()