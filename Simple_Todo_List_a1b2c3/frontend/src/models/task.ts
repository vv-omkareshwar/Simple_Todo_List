// task.ts

export interface Task {
    text: string;
    check: boolean;
}

export interface InnerTask extends Task {
    upperTaskText: string;
}

export class TaskModel {
    private static instance: TaskModel;
    private allTasks: Task[] = [];
    private innerTasks: InnerTask[] = [];

    private constructor() {}

    public static getInstance(): TaskModel {
        if (!TaskModel.instance) {
            TaskModel.instance = new TaskModel();
        }
        return TaskModel.instance;
    }

    public getAllTasks(): Task[] {
        return this.allTasks;
    }

    public getInnerTasks(): InnerTask[] {
        return this.innerTasks;
    }

    public addTask(text: string): void {
        this.allTasks.push({ text, check: false });
    }

    public addInnerTask(upperTaskText: string, mainText: string): void {
        this.innerTasks.push({ upperTaskText, mainText, check: false });
    }

    public removeTask(text: string): void {
        this.allTasks = this.allTasks.filter(task => task.text !== text);
        this.innerTasks = this.innerTasks.filter(task => task.upperTaskText !== text);
    }

    public removeInnerTask(upperTaskText: string, mainText: string): void {
        this.innerTasks = this.innerTasks.filter(
            task => !(task.upperTaskText === upperTaskText && task.mainText === mainText)
        );
    }

    public toggleTaskCheck(text: string): void {
        const task = this.allTasks.find(t => t.text === text);
        if (task) {
            task.check = !task.check;
        }
    }

    public toggleInnerTaskCheck(upperTaskText: string, mainText: string): void {
        const task = this.innerTasks.find(
            t => t.upperTaskText === upperTaskText && t.mainText === mainText
        );
        if (task) {
            task.check = !task.check;
        }
    }

    public clearAllTasks(): void {
        this.allTasks = [];
        this.innerTasks = [];
    }
}