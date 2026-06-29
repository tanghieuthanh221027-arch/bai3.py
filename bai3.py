from fastapi import FastAPI

app = FastAPI()

students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_active_student():
    active_student = []

    for student in students:
        if student["status"] == "active":
            active_student.append(student)
    if len(active_student) == 0 :
        return {"message" : "Không có sinh viên đang học" , "data" : []}
    else :
        return {"message" : "Danh sách sinh viên đang học" , "data" : active_student}
    
# input : danh sách sinh viên với các thuộc tính : id , name , status
# output mong muốn : trả về danh sách tất cả sinh viên có status = active 
# điều kiện để xác định sinh viên đang học là student["status"] == active
# các bước xử lý của API là : tạo list rỗng chứa các sinh viên active -> duyệt bằng for khi tìm thấy sẽ append vào list đã tạo -> xét nếu không có sinh viên nào sẽ trả về message là không có sinh viên nào đang học , còn có thì hiển thị 