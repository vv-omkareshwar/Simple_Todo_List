import * as TaskModels from '../src/models/task';
import { TaskService } from '../src/services/taskService';
import { Logger, LogLevel } from '../src/utils/logger';

// Mock localStorage
const localStorageMock = (() => {
  let store: { [key: string]: string } = {};
  return {
    getItem: (key: string) => store[key] || null,
    setItem: (key: string, value: string) => {
      store[key] = value.toString();
    },
    clear: () => {
      store = {};
    },
  };
})();

Object.defineProperty(window, 'localStorage', { value: localStorageMock });

// Mock DOM elements
document.body.innerHTML = `
  <div id="upperLi" class="d-none">
    <a href="#"></a>
    <button class="check"></button>
    <button class="delete-item"></button>
    <div></div>
  </div>
  <div id="innerLi" class="d-none">
    <span></span>
    <button class="inner-check"></button>
    <button class="delete-inner-item"></button>
  </div>
  <form id="addingForm">
    <input type="text" />
    <button type="submit"></button>
  </form>
  <ul id="mainList">
    <li></li>
  </ul>
  <button id="delAll"></button>
`;

describe('Todo List Application', () => {
  let taskService: TaskService;
  let logger: Logger;

  beforeEach(() => {
    localStorage.clear();
    taskService = new TaskService();
    logger = Logger.getInstance();
    logger.setLogLevel(LogLevel.ERROR); // Set to ERROR to avoid console clutter during tests
  });

  test('Add a new task', () => {
    const newTask = 'New Task';
    taskService.addTask(newTask);
    const tasks = taskService.getAllTasks();
    expect(tasks).toHaveLength(1);
    expect(tasks[0].text).toBe(newTask);
    expect(tasks[0].check).toBe(false);
  });

  test('Add a duplicate task', () => {
    const task = 'Duplicate Task';
    taskService.addTask(task);
    taskService.addTask(task);
    const tasks = taskService.getAllTasks();
    expect(tasks).toHaveLength(1);
  });

  test('Delete a task', () => {
    const task = 'Task to delete';
    taskService.addTask(task);
    taskService.deleteTask(task);
    const tasks = taskService.getAllTasks();
    expect(tasks).toHaveLength(0);
  });

  test('Toggle task check', () => {
    const task = 'Task to toggle';
    taskService.addTask(task);
    taskService.toggleTaskCheck(task, true);
    const tasks = taskService.getAllTasks();
    expect(tasks[0].check).toBe(true);
  });

  test('Add an inner task', () => {
    const upperTask = 'Upper Task';
    const innerTask = 'Inner Task';
    taskService.addTask(upperTask);
    taskService.addInnerTask(upperTask, innerTask);
    const innerTasks = taskService.getInnerTasks();
    expect(innerTasks).toHaveLength(1);
    expect(innerTasks[0].upperTaskText).toBe(upperTask);
    expect(innerTasks[0].mainText).toBe(innerTask);
  });

  test('Delete an inner task', () => {
    const upperTask = 'Upper Task';
    const innerTask = 'Inner Task to Delete';
    taskService.addTask(upperTask);
    taskService.addInnerTask(upperTask, innerTask);
    taskService.deleteInnerTask(innerTask, upperTask);
    const innerTasks = taskService.getInnerTasks();
    expect(innerTasks).toHaveLength(0);
  });

  test('Toggle inner task check', () => {
    const upperTask = 'Upper Task';
    const innerTask = 'Inner Task to Toggle';
    taskService.addTask(upperTask);
    taskService.addInnerTask(upperTask, innerTask);
    taskService.toggleInnerTaskCheck(innerTask, upperTask, true);
    const innerTasks = taskService.getInnerTasks();
    expect(innerTasks[0].check).toBe(true);
  });

  test('Delete all tasks', () => {
    taskService.addTask('Task 1');
    taskService.addTask('Task 2');
    taskService.addInnerTask('Task 1', 'Inner Task 1');
    taskService.deleteAllTasks();
    expect(taskService.getAllTasks()).toHaveLength(0);
    expect(taskService.getInnerTasks()).toHaveLength(0);
  });

  test('Load tasks from localStorage', () => {
    const tasks = [
      { text: 'Task 1', check: false },
      { text: 'Task 2', check: true },
    ];
    localStorage.setItem('allTasks', JSON.stringify(tasks));
    const loadedTaskService = new TaskService();
    const loadedTasks = loadedTaskService.getAllTasks();
    expect(loadedTasks).toHaveLength(2);
    expect(loadedTasks[0].text).toBe('Task 1');
    expect(loadedTasks[1].check).toBe(true);
  });

  test('Load inner tasks from localStorage', () => {
    const innerTasks = [
      { upperTaskText: 'Upper Task', mainText: 'Inner Task 1', check: false },
      { upperTaskText: 'Upper Task', mainText: 'Inner Task 2', check: true },
    ];
    localStorage.setItem('innerTasks', JSON.stringify(innerTasks));
    const loadedTaskService = new TaskService();
    const loadedInnerTasks = loadedTaskService.getInnerTasks();
    expect(loadedInnerTasks).toHaveLength(2);
    expect(loadedInnerTasks[0].upperTaskText).toBe('Upper Task');
    expect(loadedInnerTasks[1].check).toBe(true);
  });

  test('Logger functionality', () => {
    const errorSpy = jest.spyOn(console, 'error');
    const warnSpy = jest.spyOn(console, 'warn');
    const infoSpy = jest.spyOn(console, 'info');
    const debugSpy = jest.spyOn(console, 'debug');

    logger.error('Error message');
    logger.warn('Warning message');
    logger.info('Info message');
    logger.debug('Debug message');

    expect(errorSpy).toHaveBeenCalledWith('[ERROR] Error message');
    expect(warnSpy).not.toHaveBeenCalled();
    expect(infoSpy).not.toHaveBeenCalled();
    expect(debugSpy).not.toHaveBeenCalled();

    errorSpy.mockRestore();
    warnSpy.mockRestore();
    infoSpy.mockRestore();
    debugSpy.mockRestore();
  });
});