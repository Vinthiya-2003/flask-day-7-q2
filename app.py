from flask import Flask, request
from flask_restful import Resource, Api

app = Flask(__name__)
api = Api(app)

# In-memory storage
tasks = {}
task_counter = 1


class TaskList(Resource):
    def get(self):
        """GET /tasks -> return all tasks"""
        return {"tasks": list(tasks.values())}

    def post(self):
        """POST /tasks -> create a new task"""
        global task_counter
        data = request.get_json()

        title = data.get("title")
        if not title:
            return {"message": "Task title is required"}, 400

        tasks[task_counter] = {
            "id": task_counter,
            "title": title,
            "status": "pending"
        }
        task_counter += 1
        return {"message": "Task created", "task": tasks[task_counter - 1]}, 201


class Task(Resource):
    def get(self, id):
        """GET /tasks/<id> -> return single task"""
        if id not in tasks:
            return {"message": "Task not found"}, 404
        return tasks[id]

    def put(self, id):
        """PUT /tasks/<id> -> update task title or toggle status"""
        if id not in tasks:
            return {"message": "Task not found"}, 404

        data = request.get_json()

        # Update title if provided
        if "title" in data:
            if not data["title"]:
                return {"message": "Task title cannot be empty"}, 400
            tasks[id]["title"] = data["title"]

        # Toggle or update status if provided
        if "status" in data:
            if data["status"] not in ["pending", "done"]:
                return {"message": "Status must be 'pending' or 'done'"}, 400
            tasks[id]["status"] = data["status"]

        return {"message": "Task updated", "task": tasks[id]}

    def delete(self, id):
        """DELETE /tasks/<id> -> delete a task"""
        if id not in tasks:
            return {"message": "Task not found"}, 404
        deleted_task = tasks.pop(id)
        return {"message": "Task deleted", "task": deleted_task}


# Routes
api.add_resource(TaskList, "/tasks")
api.add_resource(Task, "/tasks/<int:id>")


if __name__ == "__main__":
    app.run(debug=True)
