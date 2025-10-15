#include <print>

class Fibo
{
public:
    Fibo() : _a(1), _b(1), _state(NOTYETSTARTED) {}
    int next()
    {
        switch (_state) {
            case NOTYETSTARTED:
                _state = FIRST_YIELDED;
                return _a;
            case FIRST_YIELDED:
                _state = SECOND_YIELDED;
                return _b;
            case SECOND_YIELDED:
                int c = _a + _b;
                _a = _b;
                _b = c;
                return c;
        }
        return (State)666;
    }

private:
    enum State {
        NOTYETSTARTED,
        FIRST_YIELDED,
        SECOND_YIELDED,
    };
    
private:
    int _a, _b;
    State _state;
};

int main()
{
    Fibo f;
    while (true)
        std::println("{}", f.next());
    
    return 0;
}
