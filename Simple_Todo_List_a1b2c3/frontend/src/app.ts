import { Task } from './models/task';
import { TaskService } from './services/taskService';
import { Logger } from './utils/logger';

class App {
    private allTasks: Task[] = [];
    private innerTasks: Task[] = [];
    private count: number = 1;
    private upperLi: HTMLElement;
    private innerLi: HTMLElement;
    private mainForm: HTMLFormElement;
    private mainInput: HTMLInputElement;
    private mainList: HTMLElement;
    private delAll: HTMLElement;
    private taskService: TaskService;
    private logger: Logger;

    constructor() {
        this.upperLi = document.getElementById("upperLi") as HTMLElement;
        this.innerLi = document.getElementById("innerLi") as HTMLElement;
        this.mainForm = document.getElementById("addingForm") as HTMLFormElement;
        this.mainInput = this.mainForm.children[0] as HTMLInputElement;
        this.mainList = document.getElementById("mainList") as HTMLElement;
        this.delAll = document.getElementById("delAll") as HTMLElement;
        this.taskService = new TaskService();
        this.logger = new Logger();

        this.eventListeners();
        this.loadTasks();
        this.loadInnerTasks();
    }

    private eventListeners(): void {
        this.mainForm.addEventListener("submit", this.addNewItem.bind(this));
        this.mainList.addEventListener("click", this.taskStuffs.bind(this));
        this.delAll.addEventListener("click", this.deleteAll.bind(this));
    }

    private createNewTask(text: string, check: boolean): void {
        const newLi = this.upperLi.cloneNode(true) as HTMLElement;
        newLi.classList.remove("d-none");
        newLi.setAttribute("id", "");

        const anchor = newLi.children[0] as HTMLAnchorElement;
        anchor.setAttribute("href", `#collapse${this.count}`);
        anchor.classList.remove("line-throught");
        anchor.innerText = text;

        if (check) {
            anchor.classList.add("line-throught");
        }

        newLi.children[3].setAttribute("id", `collapse${this.count}`);

        this.mainList.children[0].appendChild(newLi);

        this.count++;
        this.mainInput.value = "";
    }

    private addNewItem(e: Event): void {
        e.preventDefault();
        const taskText = this.mainInput.value;

        if (taskText !== "") {
            this.allTasks = this.taskService.getAllTasks();
            let isDuplicate = false;
            this.allTasks.forEach((item) => {
                if (item.text === taskText) {
                    isDuplicate = true;
                    alert("Task Already Added");
                }
            });
            if (!isDuplicate) {
                this.createNewTask(taskText, false);
                this.taskService.saveTask(taskText, true);
            }
        }
    }

    private addInnerTask(upperText: string, mainText: string, check: boolean): void {
        const tempLi = this.innerLi.cloneNode(true) as HTMLElement;
        tempLi.setAttribute("id", "");

        tempLi.childNodes.forEach((item: Node, index: number) => {
            if (index === 3 || index === 5) {
                (item as HTMLElement).classList.remove("d-none");
            }
        });

        const textElement = tempLi.children[0] as HTMLElement;
        textElement.innerText = mainText;

        if (check) {
            textElement.classList.add("line-throught");
        } else {
            textElement.classList.remove("line-throught");
        }

        let tempList: HTMLElement | null = null;
        for (let i = 1; i < this.mainList.children[0].children.length; i++) {
            if (upperText === (this.mainList.children[0].children[i].children[0] as HTMLElement).innerText) {
                tempList = this.mainList.children[0].children[i] as HTMLElement;
                break;
            }
        }

        if (tempList) {
            const innerTaskList = tempList.lastElementChild?.firstElementChild?.firstElementChild as HTMLElement;
            innerTaskList.insertBefore(tempLi, innerTaskList.lastElementChild);
        }
    }

    private taskStuffs(e: Event): void {
        e.preventDefault();
        const target = e.target as HTMLElement;

        if (target.classList.contains("delete-item")) {
            const text = (target.parentElement?.children[0] as HTMLElement).innerText;
            this.taskService.deleteTask(text);

            const tempInnerList = this.taskService.getInnerTasks();
            tempInnerList.forEach((item) => {
                if (text === item.upperTaskText) {
                    this.taskService.deleteInnerTask(item.mainText, text);
                }
            });

            target.parentElement?.remove();
        } else if (target.classList.contains("delete-inner-item")) {
            const upperText = (target.parentElement?.parentElement?.parentElement?.parentElement?.parentElement?.children[0] as HTMLElement).innerText;
            this.taskService.deleteInnerTask((target.parentElement?.children[0] as HTMLElement).innerText, upperText);
            target.parentElement?.remove();
        } else if (target.classList.contains("check")) {
            const taskText = (target.parentElement?.children[0] as HTMLElement).innerText;
            const isChecked = target.parentElement?.children[0].classList.contains("line-throught");
            this.taskService.toggleTaskCheck(taskText, !isChecked);
            target.parentElement?.children[0].classList.toggle("line-throught");
        } else if (target.classList.contains("inner-check")) {
            const upperText = (target.parentElement?.parentElement?.parentElement?.parentElement?.parentElement?.children[0] as HTMLElement).innerText;
            const innerTaskText = (target.parentElement?.children[0] as HTMLElement).innerText;
            const isChecked = target.parentElement?.children[0].classList.contains("line-throught");
            this.taskService.toggleInnerTaskCheck(innerTaskText, upperText, !isChecked);
            target.parentElement?.children[0].classList.toggle("line-throught");
        } else if (target.classList.contains("btn-add-inner-task") || target.classList.contains("i-add-inner-task")) {
            const inputElement = target.classList.contains("btn-add-inner-task") 
                ? target.parentElement?.childNodes[1] as HTMLInputElement
                : target.parentElement?.parentElement?.childNodes[1] as HTMLInputElement;
            
            const text = inputElement.value;

            if (text !== "") {
                const upperText = target.classList.contains("btn-add-inner-task")
                    ? (target.parentElement?.parentElement?.parentElement?.parentElement?.parentElement?.children[0] as HTMLElement).innerText
                    : (target.parentElement?.parentElement?.parentElement?.parentElement?.parentElement?.parentElement?.children[0] as HTMLElement).innerText;

                const isDuplicate = this.taskService.isInnerTaskDuplicate(text, upperText);
                if (!isDuplicate) {
                    this.addInnerTask(upperText, text, false);
                    this.taskService.saveInnerTask({ upperTaskText: upperText, mainText: text, check: false }, true);
                } else {
                    alert("Task Already Added");
                }
            }
            inputElement.value = "";
        }
    }

    private deleteAll(e: Event): void {
        e.preventDefault();
        const list = (e.target as HTMLElement).parentElement?.parentElement?.children[1].children[0].childNodes[1].children;
        if (list) {
            while (list.length !== 1) {
                list[list.length - 1].remove();
            }
        }
        this.taskService.deleteAllTasks();
        this.taskService.deleteAllInnerTasks();
    }

    private loadTasks(): void {
        this.allTasks = this.taskService.getAllTasks();
        this.allTasks.forEach((item) => {
            if (item.text !== "") {
                this.createNewTask(item.text, item.check);
            }
        });
    }

    private loadInnerTasks(): void {
        this.innerTasks = this.taskService.getInnerTasks();
        this.innerTasks.forEach((item) => {
            if (item.mainText !== "") {
                this.addInnerTask(item.upperTaskText, item.mainText, item.check);
            }
        });
    }
}

// Initialize the app
const app = new App();