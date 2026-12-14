This smart contract builds a **decentralized Student Management System** on Ethereum. Instead of storing student records in a centralized college database, it saves them permanently on the blockchain using three core Solidity constructs: **Structures**, **Arrays**, and **Fallback functions**.

---

### 1. Structure (`struct Student`) — Defining a Custom Record

```solidity
struct Student {
    int stud_id;
    string name;
    string department;
}

```

* A **`struct`** bundles multiple variables of different data types into one custom record type.
* Here, one `Student` record holds three fields: an integer roll/ID number (`stud_id`), a text `name`, and a text `department`.

---

### 2. Dynamic Array (`Student[] public Students`) — Storing Records on the Blockchain

```solidity
Student[] public Students;

```

* Creates a **dynamically sized array** in permanent blockchain `storage` where every slot holds one `Student` struct.
* Because it is marked `public`, Remix automatically generates a blue **`Students`** button where you can enter an array index (`0`, `1`, `2`, ...) to inspect any stored record directly.

---

### 3. Adding a Student (`add_stud`)

```solidity
function add_stud(int stud_id, string memory name, string memory department) public {
    Student memory stud = Student(stud_id, name, department);
    Students.push(stud);
}

```

* **`string memory`**: Strings are variable-length byte arrays, so Solidity requires specifying `memory` to hold them temporarily while the function runs.
* **`Student memory stud = Student(...)`**: Constructs a temporary `Student` object in memory using the three arguments you typed in Remix.
* **`Students.push(stud)`**: Appends that new `Student` struct permanently to the end of the `Students` array on the blockchain. Because this writes new data to storage, it creates a transaction and consumes **gas**.

---

### 4. Searching & Reading a Student (`getStudent`)

```solidity
function getStudent(int stud_id) public view returns (string memory, string memory) {
    for (uint i = 0; i < Students.length; i++) {
        Student memory stud = Students[i];
        if (stud.stud_id == stud_id) {
            return (stud.name, stud.department);
        }
    }
    return ("Not Found", "Not Found");
}

```

* **`public view`**: Promises that this function only **reads** data and never changes the blockchain state—so calling it in Remix costs **0 gas**.
* **`for (uint i = 0; i < Students.length; i++)`**: Loops sequentially through every record in the `Students` array from index `0` up to `Students.length - 1`.
* **Match check (`if (stud.stud_id == stud_id)`)**: If a record's ID matches the requested `stud_id`, it immediately returns both `stud.name` and `stud.department`. If the loop finishes with no match, it returns `("Not Found", "Not Found")`.

---

### 5. Fallback & Receive Functions (`fallback` & `receive`)

```solidity
fallback() external payable {
}

receive() external payable {
}

```

* **`fallback() external payable`**: A special unnamed safety-net function that executes automatically if someone sends a transaction calling a function name that **does not exist** in `Student_management` (or sends Ether with random calldata).
* **`receive() external payable`**: Executes automatically if someone sends plain Ether to the contract's address with **empty calldata** (`msg.data` is empty).
* Without these two functions, any accidental Ether transfer or mistyped function call sent directly to the contract address would automatically fail and revert.
