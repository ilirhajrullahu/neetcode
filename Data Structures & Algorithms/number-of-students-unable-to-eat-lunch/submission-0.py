class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:
        students = deque (students)
        unable_to_eat = 0
        current_sandwich = 0

        while students and unable_to_eat < len(students):
            student = students.popleft()
            if student == sandwiches[current_sandwich]:
                current_sandwich += 1
                unable_to_eat = 0
            else:
                students.append(student)
                unable_to_eat += 1;
        return unable_to_eat        