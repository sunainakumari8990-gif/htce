#include<stdio.h>
void registration()

{
char first_name[15];
char last_name[15];
long long int mobile_number;
char pasword[20];

    printf("\nenter your first name: ");
    scanf("%s",&first_name);
    printf("\nenter your last name: ");
    scanf("%s",&last_name);
    printf("\nenter your contect number: ");
    scanf("%lld",&mobile_number);
    printf("\nenter your pasword: ");
    scanf("%s",&pasword);
    
printf("\n***registration****\n");
printf("\nfirst name: %s",first_name);
printf("\nlast name: %s",last_name);
printf("\ncontect number: %lld",mobile_number);
printf("\npasword: %s",pasword);
printf("\nregistration successful!\n");
}
void login()
{char address[30];
    char full_name[20];
    char email_id[40];
    int choice;
printf("\nenter user name: ");
scanf(" %[^\n]",&full_name);
printf("\nenter your address: ");
scanf(" %[^\n]",&address);
printf("\nenter your email: ");
scanf("%s",&email_id);
printf("\nlogin successesful. welcome, %s\n",full_name);
printf("\n===user menu===\n");
printf("\n1. book a ticket");
printf("\n2. cancel a ticket");
printf("\n3. check bus status");
printf("\n4. logout");
printf("\nselect your choice: ");
scanf("%d",&choice);
if(choice>=1&&choice<=3)
{
if(choice==1)
{   int bus_number;
    int seats_number;
    printf("\nenter bus number: ");
    scanf("%d",&bus_number);
    printf("\nenter seats number: ");
    scanf("%d",&seats_number);
    printf("\nbooking successful!. %d seats booked on bus number %d",seats_number,bus_number);
    printf("\n**happy jurney**");
}
else if(choice==2)
{int bus_num;
    int number_of_seat;
    printf("\nenter bus number: ");
    scanf("%d",&bus_num);
    printf("\nenter number of seat to cancel: ");
    scanf("%d",&number_of_seat);
    printf("\ncancellation successful ! %d seats canceled on bus number %d",number_of_seat,bus_num);

}
else if(choice==3)
{int bus_number;
    printf("\nenter bus number: ");
    scanf("%d",&bus_number);
    printf("\nbus number:           %d",bus_number);
    printf("\nsource: city:         delhi");
    printf("\ndestination city:     bihar");
    printf("\ntotal seat:           50");
    printf("\navailable:            45");
    printf("\nFare:                 500.00");

}
    else
    {
    printf("\nlogout");
    }
}
}

int main()
{
registration();
printf("\n****BUS RESERVATION SYSTEM****\n");
printf("\n1. login");
printf("\n2. exit!");

int number;
printf("\nselect your number: ");
scanf("%d",&number);
if(number==1)
{
login();
}
else
{
printf("\nexit!");
}
    return 0;
}