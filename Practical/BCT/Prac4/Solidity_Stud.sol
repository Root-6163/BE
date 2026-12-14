// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract Student_management {
    // 1. Structure to store Student details
    struct Student {
        int stud_id;
        string name;
        string department;
    }

    // 2. Dynamic Array of Student structs
    Student[] public Students;

    // Function to add a new student record to the array
    function add_stud(int stud_id, string memory name, string memory department) public {
        Student memory stud = Student(stud_id, name, department);
        Students.push(stud);
    }

    // Function to search and retrieve student details by stud_id
    function getStudent(int stud_id) public view returns (string memory, string memory) {
        for (uint i = 0; i < Students.length; i++) {
            Student memory stud = Students[i];
            if (stud.stud_id == stud_id) {
                return (stud.name, stud.department);
            }
        }
        return ("Not Found", "Not Found");
    }

    // 3. Fallback & Receive functions (triggered when unknown calldata or plain Ether is sent)
    fallback() external payable {
        // Executed when a non-existent function signature is called
    }

    receive() external payable {
        // Executed when plain Ether is sent with empty calldata
    }
}
