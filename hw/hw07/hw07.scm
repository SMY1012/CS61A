(define (square n) (* n n))

(define (pow base exp) 
  (if (= exp 0 ) 1
                 (if (even? exp)    ( square (pow base (quotient exp 2))) 
                                      (* base (square (pow base ( quotient (- exp 1) 2 ))))
                                       )
                                       
                                       )
)

(define (repeatedly-cube n x)
  (if (zero? n)
      x
      (begin (define y ___) ___)))

(define (cddr s) (cdr (cdr s)))

(define (cadr s) 'YOUR-CODE-HERE)

(define (caddr s) 'YOUR-CODE-HERE)
