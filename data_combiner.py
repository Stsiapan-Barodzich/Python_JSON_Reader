class DataCombiner:
    def combine(self, rooms: list, students: list) -> list[dict]:
        rooms_dict = {room["id"]: {**room, "students": []} for room in rooms}
        for student in students:
            room_id = student.get("room")
            if room_id in rooms_dict:
                rooms_dict[room_id]["students"].append(student)
        return list(rooms_dict.values())