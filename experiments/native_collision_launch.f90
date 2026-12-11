! Link to FortEPiaNO v1.4.0, full collision matrices, flavor basis.
program native_collision_launch
#ifdef EXACT_LAUNCH
    use fpInteractions, only: launch_spectrum, launch_rotation, launch_ratio, launch_xi
#endif
    use precision, only: dl
    use fpCosmology, only: totalRadiationDensity
    use constants, only: overallFactor, collTermFactor, gLe, gLmt, gRemt
    use variables, only: correction_GF_I
    use ftqed, only: dme2_electronFull
    use fpConfig, only: initConfigIni
    use fpEquations, only: derivatives
    use fpOutput, only: allocateStoreVars, deriv_counter
    use variables, only: Ny, y_arr, w_gl_arr, feq_arr, mixMat, ntot, ixw, ixz, &
        nuDensMatVec, nuDensMatVecFD, densMat_2_vec, x_in, flavNumSqu
    implicit none
    character(len=300) :: ini
    integer :: sample, iy, i, j, offset, entry
    real(dl), parameter :: xi=0.1_dl, amps(5)=[-0.1_dl,-0.05_dl,0._dl,0.05_dl,0.1_dl]
    real(dl) :: weights(3), mode(3), rotation(3,3), rate(3,3), pi, temp_ratio
    real(dl) :: y, shape, initial_mass, actual_trace, rate_mass, rate_e, amp
    real(dl) :: prepared(3,3)
    real(dl), allocatable :: state(:), derivative(:)
    call get_command_argument(1, ini)
    call initConfigIni(trim(ini), 'launch.log')
#ifdef EXACT_LAUNCH
    call get_command_argument(2, ini)
    read(ini,*) launch_spectrum
    if (launch_spectrum < 0 .or. launch_spectrum > 2) error stop 'Invalid launch spectrum'
#endif
    deriv_counter = 0
    call allocateStoreVars
    if (flavNumSqu /= 9) error stop 'Need three coherently evolving flavors'
    allocate(state(ntot), derivative(ntot))
    weights = mixMat(1,:)**2
    mode = cshift(weights,1) - cshift(weights,2)
    rotation = 0
    do i=1,3
        do j=1,3
            rotation(i,j) = sum(mixMat(i,:)*mode*mixMat(j,:))
        end do
    end do
    pi = acos(-1._dl)
    temp_ratio = (1+30*xi**2/(7*pi**2)+15*xi**4/(7*pi**4))**(-0.25_dl)
    do sample=1,size(amps)
        amp = amps(sample)
#ifdef EXACT_LAUNCH
        launch_rotation = amp * rotation
        launch_ratio = temp_ratio
        launch_xi = xi
#endif
        do iy=1,Ny
            y = y_arr(iy)
            shape = (1/(1+exp(y/temp_ratio-xi))+1/(1+exp(y/temp_ratio+xi)))/2-feq_arr(iy)
            nuDensMatVec(iy)%im = 0
            nuDensMatVec(iy)%re = amp*shape*rotation
            do i=1,3
                nuDensMatVec(iy)%re(i,i) = nuDensMatVec(iy)%re(i,i)/feq_arr(iy)
            end do
        end do
        call densMat_2_vec(state)
        state(ixw) = 0
        state(ixz) = 0
        call derivatives(ntot, x_in, state, derivative)
        if (amp == 0._dl) write(*,'(A,1X,ES24.15)') 'NEUTRAL_FACTOR', &
            overallFactor*collTermFactor*correction_GF_I/(x_in**3*sqrt(totalRadiationDensity(x_in,1._dl)))
        if (amp == 0._dl) write(*,'(A,4(1X,ES24.15))') 'ELECTRON_INPUTS', &
            sqrt(x_in**2+dme2_electronFull(x_in,0._dl,1._dl,.false.)), gLe, gLmt, gRemt
        do iy=1,Ny
            ! The solver stores diagonal derivatives relative to f_FD and
            ! physical off-diagonal derivatives. The mass projection is real.
            offset = (iy-1)*flavNumSqu
            rate = 0
            do i=1,3
                rate(i,i) = feq_arr(iy)*derivative(offset+i)
            end do
            entry = offset+4
            do i=1,2
                do j=i+1,3
                    rate(i,j) = derivative(entry)
                    rate(j,i) = rate(i,j)
                    entry = entry+2
                end do
            end do
            y = y_arr(iy)
            ! Inspect the physical state decoded by the native derivative routine.
            prepared = nuDensMatVecFD(iy)%re
            do i=1,3
                prepared(i,i) = prepared(i,i)-feq_arr(iy)
            end do
            initial_mass = dot_product(mixMat(:,3),matmul(prepared,mixMat(:,3)))
            actual_trace = sum([(prepared(i,i),i=1,3)])
            rate_e = x_in*rate(1,1)
            rate_mass = x_in*dot_product(mixMat(:,3),matmul(rate,mixMat(:,3)))
            write(*,'(A,7(1X,ES24.15))') 'READOUT', amp, y, w_gl_arr(iy)/y, &
                initial_mass, actual_trace, rate_e, rate_mass
        end do
    end do
end program
