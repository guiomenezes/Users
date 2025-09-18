from database import db_connection, create_user, edit_user, delete_user, show_selected_user, show_user
from rich.console import Console
from time import sleep


console = Console()
db_connection()

while True:
    try:
        console.print('[bold green]MENU[/]')
        console.print('[1][bold white] Create user.[/]\n[2] [bold white]Edit user.[/]\n[3] [bold white]Delete user.[/]\n[4] [bold white]Show all users.[/]\n[5] [bold white]Exit.[/]')
        option = int(console.input('[bold yellow]OPTION: [/]'))

        if option == 1:
            first_name = str(input("Type user's first name: "))
            last_name = str(input("Type user's last name: "))
            email = str(input("Type user's email address: ")) 
            id_number = str(input("Type user's id_number: "))
            date_of_birth = str(input("Type user's date of birth (dd/mm/YYYY): "))
            create_user(first_name, last_name, email, id_number, date_of_birth)
            console.print('[bold yellow]Creating user...[/]')
            sleep(2)
            console.print('[bold green]User created successfully![/]')
            print('')
            
        if option == 2:
            while True:
                user_id = int(input("Enter with the user's id you want to edit: "))
                show_selected_user(user_id)
                user = show_selected_user(user_id)
                if user is None:
                    console.print('[bold red]ID not found.[/]')
                else:
                    console.print(30 * '[bold]-=[/]')
                    console.print(f'[bold white]ID: [/][bold blue]{user_id}[/]\n[bold white]First name: [/][bold blue]{user[0]}[/]\n[bold white]Last Name: [/][bold blue]{user[1]}[/]\n[bold white]E-mail: [/][bold blue]{user[2]}[/]\n[bold white]ID number: [/][bold blue]{user[3]}[/]\n[bold white]Date of birth: [/][bold blue]{user[4]}[/]')
                    console.print(30 * '[bold]-=[/]')
                    break          
            new_first_name = str(input("Edit user's first name: "))
            new_last_name = str(input("Edit user's last name: "))
            new_email = str(input("Edit user's email address: "))
            new_id_number = str(input("Edit user's id number: "))
            new_date_of_birth = str(input("Edit user's date of birth (dd/mm/YYYY): "))

            edit_user(user_id, new_first_name, new_last_name, new_email, new_id_number, new_date_of_birth)
            console.print("[bold yellow]Updating user's information...")
            sleep(2)
            console.print("[bold green]User's information updated successfully![/]")

        if option == 3:
            while True:
                user_id = int(input("Enter with the user's id you want to delete: "))
                show_selected_user(user_id)
                user = show_selected_user(user_id)
                if user is None:
                    console.print('[bold red]ID not found.[/]')
                else:
                    console.print(30 * '[bold]-=[/]')
                    console.print(f'[bold white]ID: [/][bold blue]{user_id}[/]\n[bold white]First name: [/][bold blue]{user[0]}[/]\n[bold white]Last Name: [/][bold blue]{user[1]}[/]\n[bold white]E-mail: [/][bold blue]{user[2]}[/]\n[bold white]ID number: [/][bold blue]{user[3]}[/]\n[bold white]Date of birth: [/][bold blue]{user[4]}[/]')
                    console.print(30 * '[bold]-=[/]')
                    break
            while True:
                confirmation = int(console.input('[bol white]Are you sure you want to delete this user? [1]Yes | [2]No: [/]'))
                if confirmation == 1:
                    delete_user(user_id)
                    console.print("[bold green]The user has been deleted successfully![/]")
                    print('')
                    break
                if confirmation == 2:
                    console.print('[bold white]User not deleted. Going back to Main Menu.[/]')
                    print('')
                    break
                else:
                    console.print('[bold red]INVALID OPTION![/]')
        
        if option == 4:
            users = show_user()
            for info_user_id, info_first_name, info_last_name, info_email, info_id_number, info_date_of_birth in users:
                console.print(f'[bold white]ID:[/] [bold blue]{info_user_id}[/]')
                console.print(f'[bold white]First name:[/] [bold blue]{info_first_name}[/]')
                console.print(f'[bold white]Last name: [/][bold blue]{info_last_name}[/]')
                console.print(f'[bold white]E-mail: [/][bold blue]{info_email}[/]')
                console.print(f'[bold white]ID number: [/][bold blue]{info_id_number}[/]')
                console.print(f'[bold white]Date of birth: [/][bold blue]{info_date_of_birth.strftime("%d/%m/%Y")}[/]')
                console.print(30 * '[bold]-=[/]')
        
        if option == 5:
            console.print('[bold green]Closing the application...[/]')
            sleep(2)
            break

        if option < 1 or option > 5:
            console.print('[bold red]INVALID OPTION![/]')
    
    except ValueError:
        console.print('[bold red]INVALID OPTION![/]')

