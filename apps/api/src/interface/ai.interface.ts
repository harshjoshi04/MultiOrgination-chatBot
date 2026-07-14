import { Observable } from "rxjs";



export interface HealthResponse {
    status: string;
    version: string;
}

interface ChatRequestEntity {
    message: string;
}

export interface ChatResponseEntity {
    message: string;
}

export interface ChatbotService {
    Health(data: {}): Observable<HealthResponse>;
    Chat(data: ChatRequestEntity): Observable<ChatResponseEntity>;
}
