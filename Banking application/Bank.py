import random
from abc import ABC,abstractmethod
class Bank(ABC):
    @abstractmethod
    def create_account(self):
        pass
    @abstractmethod
    def Deposit(self):
         pass
    @abstractmethod
    def with_draw(self):
         pass
    @abstractmethod
    def check_balance(self):
         pass
    @abstractmethod
    def display_account(self):
         pass


class sbi(Bank):
    holder_details=[]
    def create_account(self):

        new_account={}

        new_account['holder_name']=input('enter the name:-')
        new_account['mobile_number']=random.randint(6000000000,9999999999)
        new_account['Aadhar_number']=random.randint(500000000000,1000000000000)
        new_account['account_number']=random.randint(7000000000000,9999999999999)
        new_account['IFSC CODE']="SBIN01232"
        account_type=input('enter the Account_type (saving/zero):-')
        balance=0
        new_account['account_type']=account_type
        while True:
            if account_type =='saving':
                    amount=int(input('enter the amount:'))
                    if amount>=1000:
                        new_account['balance']=amount
                        break
                    else:
                        print('amount must be minimum 1000')

            elif account_type=='zero':
                amount=int(input('enter the amount:'))
                if amount>=500 and amount<=1000:
                     new_account['balance']=amount
                     break
                else:
                     print('amount must be minimum 500')

            else:
                print('enter the valid type')

        print('\n  !account created sucessfully')
        sbi.holder_details.append(new_account)
        print(new_account)

    


    def Deposit(self):
         print('-------welcome to deposit--------')
         account_number=int(input('enter the account number'))
         found=False
         while True:
                for x in sbi.holder_details:
                        if x['account_number']==account_number:
                                deposit_amount=int(input('enter the deposit amount'))
                                x['balance']+=deposit_amount
                                print('!Deposit sucessfully')
                                print(x)
                                found=True
                                break
                        else:
                             print('enter the valid account number')

    def with_draw(self):
         print('---------welcome to the withdraw--------')
         account_num=int(input('enter the account number'))
         found=False
         while True:
          
          for x in sbi.holder_details:
               if x['account_number'] == account_num:
                    withdraw=int(input('enter the with_draw amount'))
                    if x['balance']>withdraw:
                         x['balance']-=withdraw
                         print('! withdraw Sucessfully')
                         print(x)
                         found=True
                         return
                    else:
                         print('insufficent balance')

               else:
                    print('enter the valid account number')

    def check_balance(self):
         print('----------! welcome to check_balance--------')
         account_number=int(input('enter the account number'))
         while True:
              for x in sbi.holder_details:
                   if x['account_number'] == account_number:
                        print('your account_balance =',x['balance'])
                        return
                   else:
                        print('enter valid account')

    def display_account(self):
         while True:
              account_number=int(input('enter the account_number'))
              for x in sbi.holder_details:
                   if x['account_number']==account_number:
                        print(x)
                        return
                   else:
                        print('enter the valid account_number')


                        





                    
              
         
              



obj=sbi()
while True:
         print('''
                  1.create_account
                  2.Deposit
                  3.with_draw
                  4.check_balance
                  5.display_account''')  
         n= int(input('enter the option'))   
         if n==1:
              obj.create_account()
         elif n==2:
              obj.Deposit()
         elif n==3:
              obj.with_draw()
         elif n==4:
              obj.check_balance()
         elif n==5:
              obj.display_account()
         else:
              break
                             



            






                                        
        
        
         
