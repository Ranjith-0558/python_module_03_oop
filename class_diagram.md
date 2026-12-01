# Python Banking System - Class Diagram

## Classes

### Account
- name
- account_number
- balance
- transactions
- deposit()
- withdraw()
- get_balance()
- show_transactions()
- account_type()

### SavingsAccount
- account_type()

### CurrentAccount
- account_type()

### Bank
- accounts
- next_account_number
- create_account()
- find_account()

## Class Relationships

```mermaid
classDiagram

    class Account {
        -name
        -account_number
        -balance
        -transactions
        +deposit()
        +withdraw()
        +get_balance()
        +show_transactions()
        +account_type()
    }

    class SavingsAccount {
        +account_type()
    }

    class CurrentAccount {
        +account_type()
    }

    class Bank {
        +accounts
        +next_account_number
        +create_account()
        +find_account()
    }

    Account <|-- SavingsAccount
    Account <|-- CurrentAccount
    Bank o-- Account
```
