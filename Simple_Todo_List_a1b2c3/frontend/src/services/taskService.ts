import { Task } from '../models/task';

interface InnerTask extends Task {
  upperTaskText: string;
}

class TaskService {
  private allTasks: Task[] = [];
  private innerTasks: InnerTask[] = [];
  private count: number = 1;

  private upperLi: HTMLElement | null;
  private innerLi: HTMLElement | null;
  private mainForm: HTMLFormElement | null;
  private mainInput: HTMLInputElement | null;
  private mainList: HTMLElement | null;
  private delAll: HTMLElement | null;

  constructor() {
    this.upperLi = document.getElementById("upperLi");
    this.innerLi = document.getElementById("innerLi");
    this.mainForm = document.getElementById("addingForm") as HTMLFormElement;
    this.mainInput = this.mainForm?.children[0] as HTMLInputElement;
    this.mainList = document.getElementById("mainList");
    this.delAll = document.getElementById("delAll");

    this.eventListeners();
    this.loadLS();
    this.loadInnerTasks();
  }

  private eventListeners(): void {
    this.mainForm?.addEventListener("submit", this.addNewItem.bind(this));
    this.mainList?.addEventListener("click", this.taskStufs.bind(this));
    this.delAll?.addEventListener("click", this.deleteAll.bind(this));
  }

  private createNewTask(text: string, check: boolean = false): void {
    if (!this.upperLi || !this.mainList) return;

    const newLi = this.upperLi.cloneNode(true) as HTMLElement;
    newLi.classList.remove("d-none");
    newLi.setAttribute("id", "");

    const link = newLi.children[0] as HTMLAnchorElement;
    link.setAttribute("href", `#collapse${this.count}`);
    link.classList.remove("line-throught");
    link.innerText = text;

    if (check) {
      link.classList.add("line-throught");
    }

    (newLi.children[3] as HTMLElement).setAttribute("id", `collapse${this.count}`);

    this.mainList.children[0].appendChild(newLi);

    this.count++;
    if (this.mainInput) this.mainInput.value = "";
  }

  private addNewItem(e: Event): void {
    e.preventDefault();
    if (!this.mainInput) return;

    const taskText = this.mainInput.value;

    if (taskText !== "") {
      this.allTasks = JSON.parse(localStorage.getItem("allTasks") || "[]");
      if (!this.taskExists(taskText)) {
        this.createNewTask(taskText);
        this.saveLS(taskText, 1);
      } else {
        alert("Task Already Added");
      }
    }
  }

  private taskExists(text: string): boolean {
    return this.allTasks.some(task => task.text === text);
  }

  private innerTaskExists(upperText: string, mainText: string): boolean {
    return this.innerTasks.some(
      task => task.upperTaskText === upperText && task.mainText === mainText
    );
  }

  private deleteRelatedInnerTasks(upperText: string): void {
    this.innerTasks = this.innerTasks.filter(task => task.upperTaskText !== upperText);
    this.saveInnerTasks();
  }

  // ... (other methods would be similarly converted)

  private saveLS(text: string, index: number): void {
    if (index === -1) {
      localStorage.removeItem("allTasks");
      this.allTasks = [];
      this.loadLS();
    } else if (index === 0) {
      const tmp = JSON.parse(localStorage.getItem("allTasks") || "[]");
      const taskIndex = tmp.findIndex((item: Task) => item.text === text);
      if (taskIndex !== -1) {
        tmp.splice(taskIndex, 1);
        localStorage.setItem("allTasks", JSON.stringify(tmp));
      }
      this.deleteRelatedInnerTasks(text);
    } else if (index === 1) {
      const tmp = JSON.parse(localStorage.getItem("allTasks") || "[]");
      tmp.push({ text, check: false });
      localStorage.setItem("allTasks", JSON.stringify(tmp));
    }
  }

  private saveInnerTasks(): void {
    localStorage.setItem("innerTasks", JSON.stringify(this.innerTasks));
  }
}

const taskService = new TaskService();